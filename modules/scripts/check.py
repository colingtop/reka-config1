#!/usr/bin/env python3
"""鲸鲸模块库检查：schema/计数/分类/脱敏扫描，--probe 探活公开来源。"""
import json, re, sys
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
SECRET_PATTERNS = [
    r"whalefall", r"token\s*[:=]\s*[\"'][A-Za-z0-9_\-]{16,}",
    r"1[3-9]\d{9}", r"cookie\s*[:=]\s*[\"'][^\"']{16,}",
]

def main():
    data = json.loads((ROOT / "modules.json").read_text(encoding="utf-8"))
    ms = data["modules"]; errors = []
    if data["total"] != len(ms): errors.append("total 与清单长度不一致")
    if data["enabled"] != sum(m["enabled"] for m in ms): errors.append("enabled 计数不一致")
    from collections import Counter
    if data["categories"] != dict(Counter(m["category"] for m in ms)):
        errors.append("categories 计数不一致")
    for m in ms:
        if m["category"] not in ("去广告", "功能增强", "净化", "工具"):
            errors.append(f"未知分类 {m['name']}")
        if m["source_url"] and ("?" in m["source_url"] or "#" in m["source_url"]):
            errors.append(f"来源链接带参数 {m['name']}")
    for f in ROOT.rglob("*"):
        if f.is_file() and f.suffix in (".json", ".md", ".rkmod", ".py"):
            text = f.read_text(encoding="utf-8", errors="ignore")
            for pat in SECRET_PATTERNS:
                if re.search(pat, text, re.I) and f.name != "check.py":
                    errors.append(f"疑似敏感内容 {f.relative_to(ROOT)}: {pat}")
    if "--probe" in sys.argv:
        for m in ms:
            if not m["source_url"]: continue
            try:
                req = Request(m["source_url"], method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
                with urlopen(req, timeout=10) as r:
                    if r.status >= 400: errors.append(f"探活 {r.status} {m['name']}")
            except Exception as e:
                errors.append(f"探活失败 {m['name']}: {e}")
    if errors:
        print("\n".join(errors)); return 1
    print(f"OK total={data['total']} enabled={data['enabled']} categories={data['categories']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
