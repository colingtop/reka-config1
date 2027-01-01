#!/usr/bin/env python3
"""yfamily (yfamilys.com) 面板+纯去广告收集 -> reka .rkmod，更新候选库索引。

口径（GPT 方案 + Gemini 复核，2026-12-28）：
- 只收：Surge 页标签『面板·』的面板；desc/name 明示去广告/广告屏蔽/NoAd
  且不含解锁/会员/VIP/订阅的纯去广告。宁漏勿误收。
- 只登记不转：解锁/会员、签到、凭据、功能增强/工具类、含糊 App 名模块；
  融合巨包 adlite/startingad/adultra/adultraplus/adultramax 只当素材登记。
- 同 App 多格式优先 Surge（.sgmodule/.module），其余格式记 variants。
- 不安装到 reka。每日同步 cron 直接重跑本脚本：幂等，无变化不改文件
  （updated_at 只在内容变化时刷新），新出现的解锁类默认不收（白名单分类）。
"""
import collections, concurrent.futures, hashlib, importlib.util, json, pathlib, re, sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent  # modules/
BASE = "https://yfamilys.com"
PAGES = ["surge", "loon", "shadowrocket", "quantumultx", "stash"]
FUSION = {"adlite", "startingad", "adultra", "adultraplus", "adultramax"}
UNLOCK_KW = ["解锁", "会员", "VIP", "vip", "订阅", "付费", "破解", "Premium", "premium"]
AD_KW = ["去广告", "广告屏蔽", "广告拦截", "NoAd", "NoAD", "noad"]
CDN = "https://cdn.jsdmirror.com/gh/colingtop/reka-config1@main/"
FASTLY = "https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/"

spec = importlib.util.spec_from_file_location("convert", ROOT / "scripts" / "convert.py")
conv = importlib.util.module_from_spec(spec); spec.loader.exec_module(conv)
conv.REPO_SLUG["yfamilys.com"] = "yfamily"
conv.CATMAP["面板"] = "tool"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")


def page_items(page):
    html = fetch(f"{BASE}/{page}")
    items = re.findall(r'href="(https://yfamilys\.com/[^"]+)"[^>]*><button[^>]*>(.*?)</button>', html, re.S)
    return [(u, re.sub(r"<[^>]+>", "", l).strip()) for u, l in items]


def meta(text, key):
    m = re.search(rf"#!{key}\s*=\s*(.*)", text)
    return m.group(1).strip() if m else ""


def stem(url):
    return re.sub(r"\.[a-z]+$", "", url.rsplit("/", 1)[-1]).lower()


def classify(label, name, desc, url):
    txt = label + name + desc
    if stem(url) in FUSION:
        return "fusion-material"
    if label.startswith("面板·"):
        return "panel"
    if any(k in txt for k in ["签到"]):
        return "signin-registry"
    if any(k in txt for k in ["Cookie", "cookie", "凭据", "获取Token", "获取token"]):
        return "credential-registry"
    if any(k in txt for k in AD_KW) and not any(k in txt for k in UNLOCK_KW):
        return "adblock"
    if any(k in txt for k in UNLOCK_KW):
        return "unlock-registry"
    return "other-registry"


def main():
    pages = {p: page_items(p) for p in PAGES}
    variants = collections.defaultdict(list)
    for p, items in pages.items():
        for u, l in items:
            variants[stem(u)].append({"repo": "yfamilys.com", "path": u[len(BASE) + 1:], "url": u})
    surge = [(u, l) for u, l in pages["surge"] if not u.endswith(".conf")]

    def head(it):
        u, l = it
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Range": "bytes=0-4095"})
            t = urllib.request.urlopen(req, timeout=20).read(8192).decode("utf-8", "replace")
            return u, l, meta(t, "name"), meta(t, "desc"), meta(t, "author") or meta(t, "anthor")
        except Exception as e:
            return u, l, "", "", f"FETCH-FAIL {e}"

    with concurrent.futures.ThreadPoolExecutor(16) as ex:
        rows = list(ex.map(head, surge))
    kinds = collections.Counter()
    registry, cand = [], []
    for u, l, name, desc, author in rows:
        kind = classify(l, name, desc, u)
        kinds[kind] += 1
        if kind in ("panel", "adblock"):
            cand.append((kind, u, l, name, desc, author))
        else:
            registry.append({"label": l, "name": name, "desc": desc[:120], "kind": kind, "source_url": u})
    print("surge modules", len(surge), dict(kinds), "candidates", len(cand))

    # full fetch + convert candidates
    def full(c):
        kind, u, l, name, desc, author = c
        return c, fetch(u)
    with concurrent.futures.ThreadPoolExecutor(12) as ex:
        fetched = list(ex.map(full, cand))

    outdir = ROOT / "rkmod" / "yfamily"
    entries, report = [], []
    for (kind, u, l, name, desc, author), text in fetched:
        cat = "面板" if kind == "panel" else "去广告"
        risk = "R3" if stem(u) == "sub" else "R2"  # 机场面板需用户自填订阅链接
        fmt = u.rsplit(".", 1)[-1]
        e = {"name": name or l, "description": desc, "author": author or "yfamily",
             "category": cat, "risk": risk, "format": fmt,
             "source_repo": "yfamilys.com", "source_path": u[len(BASE) + 1:], "source_url": u}
        text = text.lstrip("\ufeff")
        doc, warns = conv.convert(e, text)
        doc["meta"]["homepage"] = BASE
        doc["meta"]["tags"] = [cat, "yfamilys.com", fmt]
        # panel script-name linkage (converter only warns)
        panel_scripts = {}
        in_panel = False
        for line in text.splitlines():
            s = line.strip()
            if s.startswith("["):
                in_panel = s.lower() == "[panel]"; continue
            if in_panel and "=" in s:
                pn, rest = s.split("=", 1)
                p = conv.parse_params(rest)
                if p.get("script-name"):
                    panel_scripts[conv.slug(pn.strip())] = p["script-name"]
        script_ids = {s["id"] for s in doc.get("scripts", [])}
        for panel in doc.get("panels", []):
            sn = panel_scripts.get(panel["id"])
            if sn and conv.slug(sn) in script_ids:
                panel["script"] = conv.slug(sn)
                warns = [w for w in warns if "panel script-name" not in w]
            panel["title"] = e["name"]
            if panel.get("interval", 0) < 60:
                panel["interval"] = 600
        fname = conv.slug(pathlib.Path(u).stem) + ".rkmod"
        rel = f"yfamily/{kind}/{fname}"
        p = ROOT / "rkmod" / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        header = (f"# Converted to reka .rkmod from yfamily {e['source_path']}\n"
                  f"# Source: {u} (original author: {e['author']}; via yfamilys.com, keep attribution)\n"
                  f"# Category: {cat} Risk: {risk} (MITM/remote JS: review before enabling; not installed)\n")
        if warns:
            header += "# Conversion warnings:\n" + "\n".join("# - " + w.replace("\n", " ") for w in warns) + "\n"
        body = header + conv.dump(doc)
        if not p.exists() or p.read_text(encoding="utf-8") != body:
            p.write_text(body, encoding="utf-8")
        tags = (["PANEL", "REMOTE-JS"] if kind == "panel" else ["ADBLOCK"]) + \
               (["MITM"] if doc.get("mitm") else []) + (["REMOTE-JS"] if doc.get("scripts") and kind == "adblock" else []) + \
               (["SUBSCRIPTION-ARG"] if risk == "R3" else [])
        entries.append({**e, "tags": sorted(set(tags)), "compat": "IMPORTABLE_SGMODULE",
                        "installed": False,
                        "variants": sorted(variants[stem(u)], key=lambda v: v["url"]),
                        "header_fetched": True,
                        "source_sha256": hashlib.sha256(text.encode()).hexdigest()[:16]})
        report.append({"name": e["name"], "category": cat, "risk": risk, "format": fmt,
                       "source_repo": "yfamilys.com", "source_path": e["source_path"], "source_url": u,
                       "status": "WARN" if warns else "OK", "warnings": warns,
                       "rkmod_path": "modules/rkmod/" + rel,
                       "cdn_url": CDN + "modules/rkmod/" + rel,
                       "mirror_url": FASTLY + "modules/rkmod/" + rel,
                       "counts": {k: len(doc.get(k, [])) for k in
                                  ("rules", "http-rewrites", "header-rewrites", "body-rewrites", "scripts", "map-local", "panels")},
                       "mitm_hosts": len(doc.get("mitm", {}).get("hostnames", []))})

    # registry (isolation: unlock/signin/credential/fusion/other, not converted)
    reg = {"source": BASE, "note": "yfamily 隔离登记：解锁/签到/凭据/融合巨包/其他只登记不转不装；面板+纯去广告已转 rkmod/yfamily/",
           "counts": dict(kinds), "entries": sorted(registry, key=lambda r: (r["kind"], r["label"]))}
    (outdir / "registry.json").write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    lines = ["# yfamily 隔离登记（只登记，不转不装）\n",
             f"Surge 页 {len(surge)} 个模块分类：{dict(kinds)}。面板+纯去广告已转 `panel/`、`adblock/`；以下隔离登记。\n"]
    for kind in ("fusion-material", "unlock-registry", "signin-registry", "credential-registry", "other-registry"):
        items = [r for r in reg["entries"] if r["kind"] == kind]
        lines.append(f"\n## {kind}（{len(items)}）\n")
        lines += [f"- {r['label']} · {r['name']} · {r['desc']}" for r in items]
    (outdir / "REGISTRY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # per-library README
    for kind, title in (("panel", "面板"), ("adblock", "去广告")):
        items = [r for r in report if r["rkmod_path"].split("/")[2] == kind]
        ls = [f"# yfamily {title} — reka .rkmod（{len(items)}）\n",
              "来源 yfamilys.com（Surge 格式优先），未安装，装前看 Import Report；CDN jsdmirror 优先，fastly 备。\n"]
        for r in sorted(items, key=lambda x: x["name"]):
            ls.append(f"- [{r['name']}]({r['cdn_url']}) · {r['category']} · {r['risk']} · {r['status']} · [fastly]({r['mirror_url']}) · [源]({r['source_url']})")
        (outdir / kind / "README.md").write_text("\n".join(ls) + "\n", encoding="utf-8")
    np_ = sum(1 for r in report if "/panel/" in r["rkmod_path"])
    (outdir / "README.md").write_text(
        f"# yfamily — reka .rkmod（{len(report)}）\n\n"
        "只收面板+纯去广告（解锁/签到/凭据/融合巨包隔离登记见 `REGISTRY.md`），未安装。\n\n"
        f"- [面板 panel](panel/README.md)：{np_} 个\n"
        f"- [去广告 adblock](adblock/README.md)：{len(report) - np_} 个\n"
        "- [隔离登记 REGISTRY.md](REGISTRY.md) · [registry.json](registry.json)\n"
        "- 同步脚本 `../../scripts/sync-yfamily.py`（每日同步 cron 复用，幂等）\n", encoding="utf-8")

    update_indexes(entries, report)
    print(f"converted {len(report)} panel={np_} adblock={len(report)-np_} "
          f"status={dict(collections.Counter(r['status'] for r in report))}")
    return 0


def _load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def _save(name, data):
    text = json.dumps(data, ensure_ascii=False, indent=1)
    p = ROOT / name
    if not p.exists() or p.read_text(encoding="utf-8") != text:
        p.write_text(text, encoding="utf-8"); return True
    return False


def _save_index(name, data, now):
    """Save index JSON only on semantic change (ignore updated_at and key
    order), so a no-change rerun does not churn the file/timestamp."""
    p = ROOT / name
    if p.exists():
        old = json.loads(p.read_text(encoding="utf-8"))
        a = {k: v for k, v in old.items() if k != "updated_at"}
        b = {k: v for k, v in data.items() if k != "updated_at"}
        if a == b:
            data["updated_at"] = old.get("updated_at")
            return False
    data["updated_at"] = now
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return True


def update_indexes(entries, report):
    import datetime
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds")
    # catalog.json
    cat = _load("catalog.json")
    cat["entries"] = [e for e in cat["entries"] if e["source_repo"] != "yfamilys.com"] + entries
    if not any(u["repo"] == "yfamilys.com" for u in cat["upstreams"]):
        cat["upstreams"].append({"repo": "yfamilys.com",
                                 "note": "yfamily 聚合站，只收面板+纯去广告，解锁/签到/凭据/融合巨包隔离登记"})
    cat["total_candidates"] = len(cat["entries"])
    cat["installed_matched"] = sum(1 for e in cat["entries"] if e.get("installed"))
    cat["categories"] = dict(collections.Counter(e["category"] for e in cat["entries"]))
    cat["risks"] = dict(collections.Counter(e["risk"] for e in cat["entries"]))
    cat["formats"] = dict(collections.Counter(e["format"] for e in cat["entries"]))
    _save_index("catalog.json", cat, now)
    # rkmod-report.json
    rep = [r for r in _load("rkmod-report.json") if r["source_repo"] != "yfamilys.com"] + report
    _save("rkmod-report.json", rep)
    # links.json / links.txt
    links = _load("links.json")
    # Preserve existing yfamily ids (keyed by cdn_url) so reruns are idempotent
    # even after other libraries append entries with higher ids.
    # Manual registrations (note present, format != rkmod, cdn not among the
    # converted report) are link-only collections, never deleted here:
    # e.g. id1172 阿里云盘签到 (R3, source_repo=yfamilys.com).
    report_cdns = {r["cdn_url"] for r in report}
    def _is_manual(e):
        return (e.get("source_repo") == "yfamilys.com" and e.get("note")
                and e.get("format") != "rkmod"
                and e.get("cdn_url") not in report_cdns)
    old_yfamily_ids = {e["cdn_url"]: e["id"] for e in links["entries"]
                       if e.get("source_repo") == "yfamilys.com" and not _is_manual(e)}
    links["entries"] = [e for e in links["entries"]
                        if e.get("source_repo") != "yfamilys.com" or _is_manual(e)]
    next_id = max([e["id"] for e in links["entries"]] + list(old_yfamily_ids.values()),
                  default=0) + 1
    for r in report:
        entry_id = old_yfamily_ids.get(r["cdn_url"])
        if entry_id is None:
            entry_id = next_id; next_id += 1
        links["entries"].append({"id": entry_id, "name": r["name"], "category": r["category"],
                                 "risk": r["risk"], "format": "rkmod", "installed": False,
                                 "cdn_url": r["cdn_url"], "raw_url": r["source_url"],
                                 "mirror_url": r["mirror_url"], "source_repo": "yfamilys.com"})
    links["entries"].sort(key=lambda e: e["id"])
    links["total"] = len(links["entries"])
    _save_index("links.json", links, now)
    txt = "".join(f"{e['name']}\t{e['cdn_url']}\n" for e in links["entries"])
    p = ROOT / "links.txt"
    if not p.exists() or p.read_text(encoding="utf-8") != txt:
        p.write_text(txt, encoding="utf-8")
    # links/<分类>.md : rebuild yfamily tail sections for 面板/去广告
    for catname in ("面板", "去广告"):
        items = [r for r in report if r["category"] == catname]
        p = ROOT / "links" / f"{catname}.md"
        total = cat["categories"].get(catname, 0)
        if p.exists():
            text = p.read_text(encoding="utf-8")
            text = re.sub(r"\n## yfamily.*\Z", "\n", text, flags=re.S)
            text = re.sub(rf"^# {catname}（\d+个）", f"# {catname}（{total}个）", text, flags=re.M)
        else:
            text = f"# {catname}（{total}个）\n\n每模块单独链接，复制 CDN 链接导入 reka。\n"
        text = text.rstrip() + f"\n\n## yfamily（{len(items)}个，jsdmirror 优先）\n\n"
        for r in sorted(items, key=lambda x: x["name"]):
            text += (f"- [{r['name']}]({r['cdn_url']}) · {r['risk']} · yfamily · "
                     f"[fastly]({r['mirror_url']}) · [源]({r['source_url']})\n")
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            p.write_text(text, encoding="utf-8")
    # LINKS.md counts: link-registry scope (candidates + manual + dev
    # collections), not catalog candidate scope.
    link_cats = dict(collections.Counter(e["category"] for e in links["entries"]))
    p = ROOT / "LINKS.md"; text = p.read_text(encoding="utf-8")
    text = re.sub(r"共 \d+ 个", f"共 {len(links['entries'])} 个", text, count=1)
    for catname, n in link_cats.items():
        if re.search(rf"\[{catname}（\d+个）\]", text):
            text = re.sub(rf"\[{catname}（\d+个）\]", f"[{catname}（{n}个）]", text)
        else:
            text = text.replace("- [全部链接", f"- [{catname}（{n}个）](links/{catname}.md)\n\n- [全部链接", 1)
    p.write_text(text, encoding="utf-8")
    # rkmod/README.md
    p = ROOT / "rkmod" / "README.md"; text = p.read_text(encoding="utf-8")
    text = re.sub(r"# reka \.rkmod 模块库（\d+ 转换）", f"# reka .rkmod 模块库（{len(rep)} 转换）", text)
    yline = f"- [yfamily](yfamily/README.md)：{len(report)} 个（面板 {sum(1 for r in report if '/panel/' in r['rkmod_path'])} / 去广告 {sum(1 for r in report if '/adblock/' in r['rkmod_path'])}，隔离登记见 yfamily/REGISTRY.md）"
    if "[yfamily]" in text:
        text = re.sub(r"- \[yfamily\].*", yline, text)
    else:
        text = re.sub(r"(\n状态：)", f"\n{yline}\\1", text, count=1)
    status = dict(collections.Counter(r["status"] for r in rep))
    text = re.sub(r"状态：\{[^}]*\}", f"状态：{status}", text)
    p.write_text(text, encoding="utf-8")
    # README.md / CATALOG.md counts + yfamily bullet
    # Candidate upstreams exclude link-only collection upstreams
    # (note contains 只登记链接, e.g. the 5 dev-collection repos).
    total = cat["total_candidates"]
    nup = sum(1 for u in cat["upstreams"] if "只登记链接" not in u.get("note", ""))
    nlinks = len(links["entries"])
    np_ = sum(1 for r in report if "/panel/" in r["rkmod_path"])
    ybullet = (f"- `rkmod/yfamily/`：yfamily（yfamilys.com）只收面板 {np_} + 纯去广告 {len(report)-np_}，"
               "解锁/签到/凭据/融合巨包隔离登记 `rkmod/yfamily/REGISTRY.md`；同步脚本 `scripts/sync-yfamily.py`。")
    p = ROOT / "README.md"; text = p.read_text(encoding="utf-8")
    text = re.sub(r"：\d+ 个公开上游去重后 \d+ 个", f"：{nup} 个公开上游去重后 {total} 个", text)
    text = re.sub(r"- `LINKS\.md` \+ `links/`：\d+ 个", f"- `LINKS.md` + `links/`：{nlinks} 个", text)
    text = re.sub(r"- `rkmod/`：\d+ 个候选", f"- `rkmod/`：{total} 个候选", text)
    if "yfamily " not in text.split("rkmod/`：", 1)[-1].split("）", 1)[0]:
        text = re.sub(r"(xingjiu \d+|rabbit-spec \d+)(）)", rf"\1 / yfamily {len(report)}\2", text, count=1)
    if "`rkmod/yfamily/`" in text:
        text = re.sub(r"- `rkmod/yfamily/`：.*", ybullet, text)
    else:
        text = text.replace("- `materials/yfamilys-adultramax/`", ybullet + "\n- `materials/yfamilys-adultramax/`", 1)
    p.write_text(text, encoding="utf-8")
    p = ROOT / "CATALOG.md"; text = p.read_text(encoding="utf-8")
    text = re.sub(r"- 上游 \d+ 个公开库", f"- 上游 {nup} 个公开库", text)
    yseg = f"、yfamily `yfamilys.com`（只收面板+纯去广告 {len(report)}，余隔离登记）"
    text = re.sub(r"(、yfamily `yfamilys\.com`（只收面板\+纯去广告 \d+，余隔离登记）)+", yseg, text)
    if yseg not in text:
        text = re.sub(r"(- 上游[^\n]*)", lambda m: m.group(1) + yseg, text, count=1)
    text = re.sub(r"去重后 \*\*\d+\*\* 个候选", f"去重后 **{total}** 个候选", text)
    cats = " · ".join(f"{k} {v}" for k, v in sorted(cat["categories"].items(), key=lambda x: -x[1]))
    text = re.sub(r"- 分类：[^\n]*", f"- 分类：{cats}", text, count=1)
    fmts = " · ".join(f"{k} {v}" for k, v in sorted(cat["formats"].items(), key=lambda x: -x[1]))
    text = re.sub(r"- 格式：[^\n（]*", f"- 格式：{fmts} ", text, count=1)
    if "`rkmod/yfamily/`" in text:
        text = re.sub(r"- `rkmod/yfamily/`：.*", ybullet, text)
    else:
        text = text.replace("- `materials/yfamilys-adultramax/`", ybullet + "\n- `materials/yfamilys-adultramax/`", 1)
    p.write_text(text, encoding="utf-8")
    print("catalog total", cat["total_candidates"], cat["categories"])


if __name__ == "__main__":
    sys.exit(main())
