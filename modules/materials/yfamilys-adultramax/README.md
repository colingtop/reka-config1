# yfamilys adultramax 素材（危险 · 只当素材）

> **不要整包安装、不要整包转 reka。** 原包是 yfamilys 自动维护的融合巨包，
> 含 577 条远程脚本、MITM 上千主机含银行支付。
> 这里按段拆开存，只供挑单条干净规则；金融支付与远程脚本已排除并标注。

- 来源：https://yfamilys.com/module/adultramax.sgmodule（2026-12-28 张成点名登记）
- 冻结：2026-12-28T21:55:34+08:00 · 964481 字节 · 8727 行 · sha256 `fc18156e6e14eb67…`
- 状态：素材冻结，不自动更新、不安装、不整包转换

## 分类（优化后）

| 文件 | 内容 | 风险 | 条数 |
|---|---|---|---|
| `01-rules-reject.txt` | 域名拒绝规则，无需 MITM | R1 | 2831 |
| `02-url-rewrite.txt` | URL 重写，需 MITM | R2 | 734 |
| `03-body-rewrite.txt` | Body 重写，需 MITM | R3 | 1810 |
| `04-map-local.txt` | Map Local，需 MITM | R3 | 2355 |
| `05-header-rewrite.txt` | Header 重写，需 MITM | R2 | 1 |
| `06-general.txt` | General 段 | R2 | 1 |
| `07-mitm-hosts.txt` | MITM 主机（已剔金融支付） | R4-reference-only | 1579 |

## 排除项（R4 隔离，只记计数）

- 远程脚本 577 条：整段排除，不存 script-path/pattern，名称计数见 `manifest.json`
- 金融支付相关行：Rule 85 · URL Rewrite 28 · Body Rewrite 94 · Map Local 194 · MITM 主机 97
- 排除口径：银行/支付/理财/证券/保险/钱包/淘宝京东拼多多等关键词保守剔除，宁可多剔

## 用法

哪个 App 开屏没拦住，从对应分类挑**单条**规则，审计后转 `.rkmod`，MITM 只加该 App 主机。
禁止：整包启用、引入任何远程 JS、金融支付域名 MITM、把本目录当生产配置。
