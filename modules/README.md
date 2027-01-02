# 鲸鲸模块库

张成的 reka 模块清单与自制面板，由鲸鲸维护（2026-12-28 建，与 `rules/` 规则库同仓）。

## 现状（2026-12-28 21:03 实测）

- 模块共 **76** 个，启用 **55**、禁用 **21**
- 分类：去广告 30 · 功能增强 8 · 净化 25 · 工具 13
- 清单：`modules.json`（名称、分类、启用状态、格式、来源、更新时间、说明、MITM 主机数）
- 版本：reka 清单接口未返回版本号，记 `null`，不编；自制面板版本见 `custom`

## 话费流量

- `custom/telecom-panel.rkmod`：**电信话费流量**主页面板，显示话费余额、流量已用/剩余/总量、语音、积分。手机号、服务密码、已授权设备 ID 在模块参数里自己填，不进仓库。
- 三网插件 v1.1.2（移动/联通/电信）本地留存，未公开原文，清单 `custom` 段有记录。

## 自制面板

- `custom/reka-traffic-panel.rkmod`：reka 流量面板（源码留存，当前未装）
- `custom/reka-health-panel.rkmod`：reka 健康面板，叙利亚风格（未装回）
- `custom/telecom-panel.rkmod`：电信话费流量面板

## 脱敏口径

公开版只放清单与自制面板源码。绝不放：模块参数值、token、cookie、订阅链接、抓包凭据、BoxJS 备份、私人托管地址。第三方模块只记公开来源链接（kelee、GitHub raw 等），不复制原文；私人托管的 31 个只记「私人托管地址已省略」。

## 维护

- `scripts/check.py`：清单 schema/计数/分类校验 + 密钥扫描；`--probe` 探活公开来源链接。
- 模块增删、启停后，鲸鲸重新实测清单、更新 `modules.json` 并推送；正常静默，异常才报。
- 改 reka 配置走既有规矩：云端为准、同步云端、验热重载。
## 候选库（2026-12-28 收集）

- `catalog.json` + `CATALOG.md`：8 个公开上游去重后 1170 个适合 reka 的候选模块，分类/风险/现装匹配齐全，只登记未安装。
- `LINKS.md` + `links/`：1190 个登记每模块单独 CDN 链接（1170 候选 + 2 手动收藏隔离登记 + 12 开发类收藏 + 6 loon-plugins收藏），按分类分文件；`links.txt` 每行名称+链接，`links.json` 结构化清单。
- `rkmod/`：1170 个候选全部转换成 reka 原生 `.rkmod`，按上游库分类（kelee 274 / fmz200 717 / moli-x 45 / sparkle 15 / maasea 7 / rabbit-spec 39 / xingjiu 37 / yfamily 36），每模块单独 CDN 链接见 `rkmod/<库>/README.md`；转换报告 `rkmod-report.json`，转换器 `scripts/convert.py`。未安装，装前看 Import Report。
- `rkmod/yfamily/`：yfamily（yfamilys.com）只收面板 21 + 纯去广告 15，解锁/签到/凭据/融合巨包隔离登记 `rkmod/yfamily/REGISTRY.md`；同步脚本 `scripts/sync-yfamily.py`。
- `materials/yfamilys-adultramax/`：yfamilys 去广告巨包拆分素材（2026-12-28 登记），按段分类，金融支付与远程脚本已排除标注，只挑单条用，不整包安装/转换。拆分器 `scripts/split-adultramax.py`。
- 收藏登记（2026-12-31）：`中国联通 · 签到抽奖`（Surge，lylywayr/NetWork-Module）登记在 `links/签到任务.md` #1171，仅上游链接，未复制原文、未转制通用版、未安装；rkmod 转换数仍 1170。
- 收藏登记（2026-12-31）：`阿里云盘签到 (lowking/yfamily)`（yfamilys.com）登记在 `links/签到任务.md` #1172，仅上游链接，未复制原文、未转制、未安装；rkmod 转换数仍 1170。
- 开发类收藏（2027-01-01）：12 个登记在 `links/开发.md` #1173–#1184（官方 Sub-Store/Script-Hub/BoxJS Surge 版、loopback、域名采集、运行监控、版本雷达、GitHub 429、CF IP 优选、API 余额、TF 监控、NodeSeek 签到 R3 隔离）；仅上游链接，未复制原文、未转制、未安装；rkmod 转换数仍 1170。每日同步：新上游登记进 `catalog.json` upstreams，随现有每日 04:30 上游差异检查更新，不新建定时任务，只进仓库不自动安装。
- loon-plugins收藏（2027-01-02）：devchristian1337/loon-plugins（MIT）6 个登记 #1185–#1190（Badoo/Tinder/X网页版去广告 R2；Spotify/SoundCloud/YouTube 含解锁 R3 隔离）；仅上游链接，未复制原文、未转制、未安装；rkmod 转换数仍 1170。每日同步：上游登记进 `catalog.json` upstreams，随现有每日 04:30 上游差异检查，不新建定时任务，只进仓库不自动安装。
