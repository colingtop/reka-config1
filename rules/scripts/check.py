#!/usr/bin/env python3
"""鲸鲸规则库每日检查：探活上游链接 + 校验 custom YAML。只查不改配置。

用法: python3 check.py [--dry-run]
退出码 0=全过, 1=有异常(打印清单)。
"""
import json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def head(url):
    # cdn.jsdelivr.net 在部分出口 403，探活走 fastly 镜像（同一文件）
    url = url.replace("https://cdn.jsdelivr.net/", "https://fastly.jsdelivr.net/")
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "jingjing-rules-check"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status
    except Exception:
        # 部分 CDN 不支持 HEAD，退回 GET 只读头
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "jingjing-rules-check"})
            with urllib.request.urlopen(req, timeout=15) as r:
                body = r.read(65536)
                if r.status == 200 and len(body) < 10:
                    return "empty-body"
                return r.status
        except Exception as e:
            return str(e)[:80]

def main():
    dry = "--dry-run" in sys.argv
    problems = []
    data = json.load(open(os.path.join(ROOT, "upstream.json")))
    urls = [(i["id"], i["url"]) for i in data["rule_sets"] if i.get("url")]
    print(f"upstream rule_sets={len(data['rule_sets'])} geosite_geoip={len(data['geosite_geoip'])} urls={len(urls)}")
    if not dry:
        for rid, url in urls:
            st = head(url)
            if st != 200:
                problems.append(f"探活失败 {rid}: {st}")
    # custom YAML 校验（无 yaml 库时退回结构检查）
    try:
        import yaml
    except ImportError:
        yaml = None
    seen = {}
    for fn in sorted(os.listdir(os.path.join(ROOT, "custom"))):
        if not fn.endswith(".yaml"):
            continue
        path = os.path.join(ROOT, "custom", fn)
        text = open(path).read()
        if yaml:
            try:
                d = yaml.safe_load(text) or {}
            except Exception as e:
                problems.append(f"YAML 解析失败 {fn}: {e}")
                continue
            payload = d.get("payload") or []
        else:
            payload = [l.strip("- ").strip() for l in text.splitlines() if l.strip().startswith("- ")]
        for entry in payload:
            if entry in seen:
                problems.append(f"遮蔽/重复 {entry} 同时在 {seen[entry]} 与 {fn}")
            seen[entry] = fn
        print(f"custom {fn}: payload={len(payload)}")
    if problems:
        print("异常:")
        for p in problems:
            print(" -", p)
        return 1
    print("全过" + (" (dry-run 未探活)" if dry else ""))
    return 0

if __name__ == "__main__":
    sys.exit(main())
