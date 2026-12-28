#!/usr/bin/env python3
"""鲸鲸规则库每日检查：schema/重复校验 + 探活(原地址与镜像分开报,含内容特征) + custom 遮蔽分析。只查不改配置。

用法: python3 check.py [--dry-run]   # dry-run 不联网，只做本地校验
退出码 0=全过(提示不算异常), 1=有异常。
"""
import json, os, re, sys, urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
UA = {"User-Agent": "clash.meta"}  # kelee 只认 clash 客户端 UA，其他 UA 回 403
RULE_LINE = re.compile(r"^(DOMAIN|DOMAIN-SUFFIX|DOMAIN-KEYWORD|IP-CIDR|IP-CIDR6|GEOSITE|GEOIP|PROCESS-NAME|URL-REGEX|USER-AGENT),", re.I)

def fetch(url, limit=262144):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status, r.read(limit)

def content_ok(body, fmt):
    """内容特征抽查：防 200 错误页/空文件。返回 (ok, 说明)。"""
    text = body.decode("utf-8", "ignore")
    if len(body) < 20:
        return False, f"内容过短({len(body)}B)"
    if "<html" in text[:2000].lower():
        return False, "疑似 HTML 错误页"
    if fmt == "yaml":
        if "payload:" not in text:
            return False, "yaml 无 payload:"
        n = sum(1 for l in text.splitlines() if l.strip().startswith("- "))
        return (n > 0), f"payload条目抽查={n}"
    n = sum(1 for l in text.splitlines() if RULE_LINE.match(l.strip()))
    return (n > 0), f"规则行抽查={n}"

def mirror_of(url):
    if "cdn.jsdelivr.net" in url:
        return url.replace("https://cdn.jsdelivr.net/", "https://fastly.jsdelivr.net/")
    return None

def suffix_of(entry):
    p = [x.strip() for x in str(entry).split(",")]
    if len(p) >= 2 and p[0].upper() in ("DOMAIN", "DOMAIN-SUFFIX"):
        return p[0].upper(), p[1].lower().lstrip(".")
    return None, None

def covered(domain, suffix):
    """按域名标签边界判断 suffix 是否覆盖 domain。"""
    return domain == suffix or domain.endswith("." + suffix)

def main():
    dry = "--dry-run" in sys.argv
    problems, hints = [], []
    data = json.load(open(os.path.join(ROOT, "upstream.json")))
    sets, geo, custom = data.get("rule_sets", []), data.get("geosite_geoip", []), data.get("custom", [])
    print(f"upstream rule_sets={len(sets)} geosite_geoip={len(geo)} custom={len(custom)}")

    # ---- schema / 重复 ----
    for label, items, required in [
        ("rule_sets", sets, ["id", "name", "source", "behavior", "format", "url", "policy", "order"]),
        ("geosite_geoip", geo, ["type", "category", "policy", "order"]),
        ("custom", custom, ["id", "file", "policy", "url", "behavior", "format"]),
    ]:
        for it in items:
            for f in required:
                if it.get(f) in (None, ""):
                    problems.append(f"schema缺字段 {label} {it.get('id') or it.get('category')}: {f}")
    for label, keys in [("id", [s["id"] for s in sets + custom]),
                        ("url", [s["url"] for s in sets if s.get("url")]),
                        ("order", [s["order"] for s in sets + geo if s.get("order")])]:
        dup = [k for k, c in Counter(keys).items() if c > 1]
        if dup:
            problems.append(f"{label} 重复: {dup}")
    orders = [s["order"] for s in sets + geo if s.get("order")]
    if orders != sorted(orders) and [s["order"] for s in sets] != sorted(s["order"] for s in sets):
        hints.append("order 与清单排列不一致，核对是否漂移")

    # ---- custom 载入 + 遮蔽 ----
    try:
        import yaml
    except ImportError:
        yaml = None
    payloads = {}
    for fn in sorted(os.listdir(os.path.join(ROOT, "custom"))):
        if not fn.endswith(".yaml"):
            continue
        text = open(os.path.join(ROOT, "custom", fn)).read()
        if yaml:
            try:
                payload = (yaml.safe_load(text) or {}).get("payload") or []
            except Exception as e:
                problems.append(f"YAML 解析失败 {fn}: {e}"); continue
        else:
            payload = [l.strip("- ").strip() for l in text.splitlines() if l.strip().startswith("- ")]
        payloads[fn] = [str(x) for x in payload]
        print(f"custom {fn}: payload={len(payload)}")
    # 层内优先级顺序（与 README 一致，allowlist 在 reject 前）
    layer = ["allowlist-direct.yaml", "allowlist-proxy.yaml", "reject-extra.yaml", "ai-extra.yaml", "cn-direct-extra.yaml"]
    seen = []  # (entry, file, kind, domain)
    for fn in layer:
        for entry in payloads.get(fn, []):
            kind, dom = suffix_of(entry)
            for e2, f2, k2, d2 in seen:
                if entry == e2:
                    if f2.startswith("allowlist") and fn == "reject-extra.yaml":
                        hints.append(f"allowlist/reject 同条 {entry}：allowlist 在前生效，reject 条目冗余可删")
                    else:
                        problems.append(f"重复条目 {entry} 同时在 {f2} 与 {fn}")
                elif dom and d2 and k2 == "DOMAIN-SUFFIX" and covered(dom, d2):
                    hints.append(f"遮蔽 {fn} 的 {entry} 被在先的 {f2} 后缀 {d2} 覆盖")
            seen.append((entry, fn, kind, dom))
    # geosite 盖 custom（custom 非空且联网时，拉 cn/ads/ai 分类后缀集比对）
    custom_doms = [(fn, e, suffix_of(e)[1]) for fn in layer for e in payloads.get(fn, []) if suffix_of(e)[1]]
    if custom_doms and not dry:
        for cat, fn_scope in [("cn", "cn-direct-extra.yaml"), ("category-ads-all", "reject-extra.yaml"),
                              ("category-ai-!cn", "ai-extra.yaml")]:
            try:
                _, body = fetch(f"https://fastly.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/{cat}.yaml", 8 << 20)
                suffixes = [l.strip()[3:].strip() for l in body.decode("utf-8", "ignore").splitlines()
                            if l.strip().startswith("- +.")]
                sset = set(suffixes)
                for fn, entry, dom in custom_doms:
                    if fn != fn_scope:
                        continue
                    parts = dom.split(".")
                    if any(".".join(parts[i:]) in sset for i in range(len(parts))):
                        hints.append(f"geosite盖custom {entry} 已被 geosite:{cat} 覆盖，custom 条目可能冗余")
            except Exception as e:
                hints.append(f"geosite:{cat} 覆盖检查未跑成: {str(e)[:60]}")

    # ---- 探活：原地址与镜像分开报 ----
    if not dry:
        for s in sets:
            url, fmt = s["url"], s.get("format")
            mir = mirror_of(url)
            results = {}
            for label, u in [("原地址", url)] + ([("镜像", mir)] if mir else []):
                try:
                    st, body = fetch(u)
                    ok, why = content_ok(body, fmt)
                    results[label] = (st == 200 and ok, f"{st} {why}")
                except Exception as e:
                    results[label] = (False, str(e)[:60])
            if all(v[0] for v in results.values()):
                continue
            detail = "；".join(f"{k}:{v[1]}" for k, v in results.items())
            if any(v[0] for v in results.values()):
                hints.append(f"探活部分失败 {s['id']}（{detail}）——有一路通，reka 拉取不受影响但留意")
            else:
                problems.append(f"探活全失败 {s['id']}（{detail}）")
    if hints:
        print("提示:")
        for h in hints: print(" -", h)
    if problems:
        print("异常:")
        for p in problems: print(" -", p)
        return 1
    print("全过" + (" (dry-run 未探活)" if dry else ""))
    return 0

if __name__ == "__main__":
    sys.exit(main())
