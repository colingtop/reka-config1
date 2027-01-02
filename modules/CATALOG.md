# reka 模块候选库（公开收集）

2026-12-28 收集。**只收集登记，未安装未确认**；装哪个张成点名再装。

## 规模

- 上游 8 个公开库（杏九为每App一仓）：可莉 `fkingikelee/fkikelee`、Maasea `Maasea/sgmodule`、奶思 `fmz200/wool_scripts`、Moli-X `Moli-X/Resources`、Sparkle `kokoryh/Sparkle`、Rabbit-Spec `Rabbit-Spec/Surge`（Master，Panel/Spec 39 个 sgmodule）、杏九 `xingjiu29/XinG9`（37 个App去广告，Loon 全有/Surge 23/QX 18）、yfamily `yfamilys.com`（只收面板+纯去广告 36，余隔离登记）
- 原始文件 2602 个，跨格式/同名去重后 **1170** 个候选（杏九37个单独目录保留，净新增App 11/同名重复22/同App别名4）（`catalog.json`，含变体链接）
- 分类：去广告 1000 · 功能增强 62 · 工具 54 · 解锁 23 · 面板 21 · 凭据获取 8 · 签到任务 2
- 格式：sgmodule 829 · lpx 274 · plugin 53 · module 14 （reka 官方支持 .rkmod/.sgmodule/.plugin/.stoverride/rewrite；.lpx 现装用；.module 未测）
- 与现装 76 个匹配 25 个（`installed: true`），其余为候选

## 风险口径（GPT 分级 + Gemini 复核）

- R2 中风险 1063（杏九37全R2：MITM+远程JS，拍机堂无JS）：多含 MITM/远程 JS，装前看 Import Report 的 MITM 主机范围
- R3 高风险 9：cookie/token 抓取、签到定时任务，默认隔离禁用
- R4 极高风险 22：VIP/解锁类，仅登记不推荐安装
- 分类基于模块头部抓取（1052/1071 成功），非全文审计；可导入不等于安全/有效

## 值得先看的候选（未装）

- 工具：DNS防泄露、代理链路检测、WARP节点查询、阿里 DNS、Script-Hub（reka 内置 Sub-Store，Sub-Store 类不用装）
- 功能增强：YouTube增强、Spotify歌词增强、MTProto（Telegram 转圈优化）、微信阅读精简、Bilibili Helper
- 去广告：942 个按 App 名在 `catalog.json` 里搜，现装已覆盖常用 App，新 App 有广告再点名装对应一个，别全装（冲突/卡顿）

## 维护

- 第三方只记公开来源链接，不复制原文；无参数值/token/cookie/订阅
- 上游更新后重跑收集：GitHub tree 拉取 → 跨格式去重（原作者优先）→ 头部抓取分类 → 风险标记

## 素材库（非候选，不安装）

- `rkmod/yfamily/`：yfamily（yfamilys.com）只收面板 21 + 纯去广告 15，解锁/签到/凭据/融合巨包隔离登记 `rkmod/yfamily/REGISTRY.md`；同步脚本 `scripts/sync-yfamily.py`。
- `materials/yfamilys-adultramax/`：融合巨包拆分素材，R1 规则 / R2 URL·Header / R3 Body·MapLocal只参考 / R4 MITM隔离，金融支付与 577 条远程脚本 R4 隔离排除。只挑单条，禁止整包启用。

## 手动收藏隔离登记（非候选计数）

- `中国联通 · 签到抽奖`（lylywayr/NetWork-Module，Surge）：张成 2026-12-31 收藏，登记在 `links/签到任务.md` #1171；未审计、未转制、未安装，不计入 1170 候选。
- `阿里云盘签到 (lowking/yfamily)`（yfamilys.com，module）：张成 2026-12-31 收藏，登记在 `links/签到任务.md` #1172；R3 未审计、未转制、未安装，不计入 1170 候选。
- `开发类收藏（12个）`（2027-01-01）：登记在 `links/开发.md` #1173–#1184，官方源优先（Sub-Store/Script-Hub/BoxJS 官方 Surge 版 + yisaings loopback + zhiaon 开发工具）；R3 三个（版本更新雷达/API余额总览/NodeSeek签到）隔离登记；未复制原文、未转制、未安装，不计入 1170 候选。每日同步：5 个新上游已登记进 `catalog.json` upstreams，随现有每日 04:30 上游差异检查，不新建定时任务；严禁 Lanxu/hub.kelee.one 源。
- `loon-plugins收藏（6个）`（2027-01-02）：devchristian1337/loon-plugins MIT，登记 #1185–#1190（去广告3 R2 / 解锁3 R3隔离）；未复制原文、未转制、未安装，不计入 1170 候选。每日同步：上游已登记进 `catalog.json` upstreams，随每日 04:30 上游差异检查。
