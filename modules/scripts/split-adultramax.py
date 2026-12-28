#!/usr/bin/env python3
"""拆分 yfamilys adultramax 当素材存仓库：按段分类，排除金融支付与远程脚本。
不安装、不整包转 reka。远程脚本整段隔离（只记计数/名称，不存 script-path）；
金融支付相关行从可用素材剔除，只在 manifest 记计数与命中关键词。
用法: split-adultramax.py [源文件或URL]  默认拉原链接，冻结 sha256 记 manifest。
"""
import hashlib, json, re, sys
from collections import Counter
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import Request, urlopen

SRC_URL = "https://yfamilys.com/module/adultramax.sgmodule"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "materials" / "yfamilys-adultramax"
CST = timezone(timedelta(hours=8))

# 金融/支付/电商支付相邻关键词（保守，宁可多剔）
FIN = re.compile(r"(?i)(bank|alipay|wechatpay|tenpay|unionpay|icbc|ccb\.|abchina|boc\.|bankcomm|cmbchina|psbc|citic|spdb|cmbc|cebbank|pingan|finance|licai|fund|securities|stock|insurance|wallet|checkout|pay\.|payment|taobao|tmall|jd\.com|jingdong|pinduoduo|yangkeduo|meituan.*pay|10086.*pay|feidee|ssjlicai|money|loan|credit|huabei|jiebei|baihang|zhima)")
SECTION_FILE = {
    "[Rule]": ("01-rules-reject.txt", "R1", "域名拒绝规则，无需 MITM"),
    "[URL Rewrite]": ("02-url-rewrite.txt", "R2", "URL 重写，需 MITM"),
    "[Body Rewrite]": ("03-body-rewrite.txt", "R3", "Body 重写，需 MITM"),
    "[Map Local]": ("04-map-local.txt", "R3", "Map Local，需 MITM"),
    "[Header Rewrite]": ("05-header-rewrite.txt", "R2", "Header 重写，需 MITM"),
    "[General]": ("06-general.txt", "R2", "General 段"),
}

def load(arg):
    if arg and Path(arg).exists():
        return Path(arg).read_bytes()
    req = Request(arg or SRC_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(req, timeout=60) as r:
        return r.read()

def main():
    raw = load(sys.argv[1] if len(sys.argv) > 1 else None)
    text = raw.decode("utf-8", "ignore")
    sha = hashlib.sha256(raw).hexdigest()
    OUT.mkdir(parents=True, exist_ok=True)
    buckets = {v[0]: [] for v in SECTION_FILE.values()}
    stats = Counter(); fin_hits = Counter(); script_names = Counter()
    mitm_hosts = []
    sec = None
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("[") and s.endswith("]"):
            sec = s; continue
        if not s or s.startswith("#") or sec is None:
            continue
        stats[f"total_{sec}"] += 1
        if sec == "[Script]":
            # 远程脚本整段排除：不存 script-path/pattern 原文，只记名称计数
            stats["excluded_remote_script"] += 1
            m = re.match(r"([^=\s]+)\s*=", s)
            if m: script_names[m.group(1)] += 1
            continue
        if sec == "[MITM]":
            if "hostname" in s:
                hosts = [h.strip() for h in s.split("=", 1)[1].replace("%APPEND%", "").split(",") if h.strip()]
                for h in hosts:
                    if FIN.search(h):
                        stats["excluded_mitm_financial"] += 1
                        fin_hits[h] += 1
                    else:
                        mitm_hosts.append(h)
            continue
        if sec in SECTION_FILE:
            if FIN.search(s):
                stats[f"excluded_financial_{sec}"] += 1
                continue
            if "script-path" in s or re.search(r"https?://\S+\.js\b", s):
                stats["excluded_remote_script_ref"] += 1
                continue
            buckets[SECTION_FILE[sec][0]].append(s)
    # 去重保序
    files = {}
    for fname, lines in buckets.items():
        seen = set(); uniq = [l for l in lines if not (l in seen or seen.add(l))]
        risk, desc = next((v[1], v[2]) for v in SECTION_FILE.values() if v[0] == fname)
        header = (f"# yfamilys adultramax 素材拆分 · {desc} · 风险 {risk}\n"
                  f"# 来源 {SRC_URL} · 冻结 sha256 {sha[:16]}… · 已剔除金融支付/远程脚本\n"
                  f"# 只当素材挑单条用，不整包安装。条数 {len(uniq)}\n")
        (OUT / fname).write_text(header + "\n".join(uniq) + "\n", encoding="utf-8")
        files[fname] = {"count": len(uniq), "risk": risk, "desc": desc}
    mitm_hosts = sorted(set(mitm_hosts))
    (OUT / "07-mitm-hosts.txt").write_text(
        f"# MITM 主机素材 · 风险 R4 仅参考不继承 · 已剔除金融支付主机\n# 来源 {SRC_URL} · 条数 {len(mitm_hosts)}\n"
        "# 只挑单 App 需要的主机，别整表启用。\n" + "\n".join(mitm_hosts) + "\n", encoding="utf-8")
    files["07-mitm-hosts.txt"] = {"count": len(mitm_hosts), "risk": "R4-reference-only", "desc": "MITM 主机（已剔金融支付）"}
    manifest = {
        "name": "yfamilys-adultramax (Reference Only)",
        "source_url": SRC_URL, "homepage": "https://yfamilys.com",
        "status": "material_only_frozen_not_installed_not_converted",
        "risk": "CRITICAL整包 / Rule R1 / URL/Header R2 / Body/MapLocal R3只参考 / MITM与排除项 R4隔离",
        "fetched_at": datetime.now(CST).isoformat(timespec="seconds"),
        "source_sha256": sha, "source_bytes": len(raw), "source_lines": len(text.splitlines()),
        "files": files, "stats": dict(sorted(stats.items())),
        "excluded": {
            "remote_script_lines": stats["excluded_remote_script"],
            "remote_script_names_top": script_names.most_common(20),
            "note": "远程脚本不存 script-path/pattern 原文；金融支付行不进可用素材，只记计数。",
            "financial_mitm_hosts_sample": [h for h, _ in fin_hits.most_common(30)],
        },
        "usage": "哪个 App 开屏没拦住，再从对应分类挑单条干净规则转 .rkmod；禁止整包启用、禁止引入远程 JS、禁止金融支付域名 MITM。",
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    readme = f"""# yfamilys adultramax 素材（危险 · 只当素材）

> **不要整包安装、不要整包转 reka。** 原包是 yfamilys 自动维护的融合巨包，
> 含 {stats['excluded_remote_script']} 条远程脚本、MITM 上千主机含银行支付。
> 这里按段拆开存，只供挑单条干净规则；金融支付与远程脚本已排除并标注。

- 来源：{SRC_URL}（2026-12-28 张成点名登记）
- 冻结：{manifest['fetched_at']} · {len(raw)} 字节 · {manifest['source_lines']} 行 · sha256 `{sha[:16]}…`
- 状态：素材冻结，不自动更新、不安装、不整包转换

## 分类（优化后）

| 文件 | 内容 | 风险 | 条数 |
|---|---|---|---|
""" + "\n".join(f"| `{k}` | {v['desc']} | {v['risk']} | {v['count']} |" for k, v in files.items()) + f"""

## 排除项（R4 隔离，只记计数）

- 远程脚本 {stats['excluded_remote_script']} 条：整段排除，不存 script-path/pattern，名称计数见 `manifest.json`
- 金融支付相关行：Rule {stats['excluded_financial_[Rule]']} · URL Rewrite {stats['excluded_financial_[URL Rewrite]']} · Body Rewrite {stats['excluded_financial_[Body Rewrite]']} · Map Local {stats['excluded_financial_[Map Local]']} · MITM 主机 {stats['excluded_mitm_financial']}
- 排除口径：银行/支付/理财/证券/保险/钱包/淘宝京东拼多多等关键词保守剔除，宁可多剔

## 用法

哪个 App 开屏没拦住，从对应分类挑**单条**规则，审计后转 `.rkmod`，MITM 只加该 App 主机。
禁止：整包启用、引入任何远程 JS、金融支付域名 MITM、把本目录当生产配置。
"""
    (OUT / "README.md").write_text(readme, encoding="utf-8")
    print(json.dumps({"sha": sha[:16], "files": files, "stats": dict(stats)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
