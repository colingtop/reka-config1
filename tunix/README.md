# Tunix 配置（reka 复刻）

由 reka 仓库云同步配置复刻（2027-01-02）：36 组 / 83 条规则 / 57 个规则集（2027-01-02 精简：Youtube 并入国外流媒体，Twitter/Github/Google 并入国外平台，删无引用英国组及主备英国子组，AI 三条 GEOSITE 由 category-ai-!cn 覆盖删去，Telegram 两集并集为 local-telegram，兜底改指地区组+双机场），双机场主力花云（IEPL）/备用 ENET 分开筛选，DNS IP 版加密 DoH 分流，ts.net 走 MagicDNS 100.100.100.100。

## 导入前必改

`providers` 两个订阅是占位（example.com），导入前把 `花云主力`、`ENET备用` 的 `url` 换成自己的订阅链接。占位未换时 Tunix 会报 No Usable Proxy，属正常。含真实订阅的版本只放私库，不要公开分享（导出文件含节点密码和订阅链接）。

## 导入步骤

- iPhone/iPad：More › Profiles › Add Subscription… 填本文件 raw 链接，或 Import File… 选文件；再选 Use Profile 启用。
- Mac：Settings › Profiles › + › Add from URL… / Import File…，预览后 Use Profile。
- 导入后看 Skipped Items（跳过项）清单，再测百度直连、Google、ChatGPT、Telegram。
- 插件信任、Tailscale 登录是设备状态，不随配置走：新设备要重新批准插件、在 More › Tailscale 登录。

## 规则集来源（2027-01-02 更新）

可莉（rule.kelee.one）规则集已全部去掉：原 27 个（GoogleVoice、HBO、Hulu、多邻国、PikPak、Pinterest、Protonmail、Siri、Snap、TapTap、TeraBox、Tmdb、VK、转转、网易云、中国电信、中国移动、中国联通、银联、AmazonPrimeVideo、AppleTV、Twitch、Bahamut、AbemaTV、BiliBiliIntl、Steam、Notion）全部换成 blackmatrix7 同名 Clash 集经 cdn.jsdmirror.com 镜像，逐个探活 200，无一删除、无 kelee 残留。自家仓库 rules/ 只有 custom 集、无对应项，故用等价镜像。providers 占位 example.com 仍需本地换订阅。

## 与 reka 的差异

- DNS policy 不支持 geosite:cn/geolocation-!cn，改为 +.cn 走国内 DoH、默认国际 DoH；AI 域名走国际 DoH（未绑日本组出站）。
- 地区 smart 组用 prefer: order（主力优先），reka 的 policy-priority 权重无等价项。
- pre-matching 未列入 Tunix 文档，已去掉；category 分组改为 group-order 显示顺序。
- 未实机验证，以手机导入后 Skipped Items 和实际路由为准。

文档：https://docs.tunix.cc （Profile Format / Importing Profiles / DNS / Plugins / Tailscale）
