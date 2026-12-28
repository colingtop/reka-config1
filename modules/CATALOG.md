# reka 模块候选库（公开收集）

2026-12-28 收集。**只收集登记，未安装未确认**；装哪个张成点名再装。

## 规模

- 上游 6 个公开库：可莉 `fkingikelee/fkikelee`、Maasea `Maasea/sgmodule`、奶思 `fmz200/wool_scripts`、Moli-X `Moli-X/Resources`、Sparkle `kokoryh/Sparkle`、Rabbit-Spec `Rabbit-Spec/Surge`（Master，Panel/Spec 39 个 sgmodule）
- 原始文件 2602 个，跨格式/同名去重后 **1097** 个候选（`catalog.json`，含变体链接）
- 分类：去广告 948 · 功能增强 62 · 工具 54 · 解锁 23 · 凭据获取 8 · 签到任务 2
- 格式：sgmodule 783 · lpx 274 · plugin 39 · module 1（reka 官方支持 .rkmod/.sgmodule/.plugin/.stoverride/rewrite；.lpx 现装用；.module 未测）
- 与现装 76 个匹配 25 个（`installed: true`），其余为候选

## 风险口径（GPT 分级 + Gemini 复核）

- R2 中风险 1027：多含 MITM/远程 JS，装前看 Import Report 的 MITM 主机范围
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

- `materials/yfamilys-adultramax/`：融合巨包拆分素材，R1 规则 / R2 URL·Header / R3 Body·MapLocal只参考 / R4 MITM隔离，金融支付与 577 条远程脚本 R4 隔离排除。只挑单条，禁止整包启用。
