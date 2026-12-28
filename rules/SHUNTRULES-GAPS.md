# ShuntRules 缺口清单（缺那补那，备选未引用）

2026-12-28 对比：reka 现用外部规则集 54 + geosite/geoip 18，与 luestr/ShuntRules 目录 668 个 Clash 条目。以下为现用未覆盖、且与张成常用场景相关者；链接均已实测 200（clash UA，payload 正常），规则数为文件头 RuleCount。**2026-12-28 张成说全补，22 个已补入 reka 云端配置并同步两库**（国内14 direct order167–180；国外8 order184–191，窄规则排 globalmedia 前防遮蔽，与下表建议位略有调整）；upstream.json 已同步 policy/order，check.py 探活覆盖。

## 优先补：国内 App 直连（现靠 geosite:cn 兜底，App 级更准、防误走代理）

| 规则集 | 链接 | 规则数 | 建议 policy | 建议 order |
|---|---|---|---|---|
| 拼多多 Pinduoduo | https://rule.kelee.one/Clash/Pinduoduo.yaml | 3 | direct | 167 起顺延（twitter 后、microsoft 前） |
| 滴滴 DiDi | https://rule.kelee.one/Clash/DiDi.yaml | 25 | direct | 同上 |
| 美团 MeiTuan | https://rule.kelee.one/Clash/MeiTuan.yaml | 7 | direct | 同上 |
| 支付宝 AliPay | https://rule.kelee.one/Clash/AliPay.yaml | 21 | direct | 同上（支付类宁可直连） |
| 12306 | https://rule.kelee.one/Clash/12306.yaml | 15 | direct | 同上 |
| 网易云音乐 NetEaseMusic | https://rule.kelee.one/Clash/NetEaseMusic.yaml | 30 | direct | 同上 |
| 腾讯视频 TencentVideo | https://rule.kelee.one/Clash/TencentVideo.yaml | 51 | direct | 同上 |
| 爱奇艺 iQIYI | https://rule.kelee.one/Clash/iQIYI.yaml | 62 | direct | 同上 |
| 中国电信 ChinaTelecom | https://rule.kelee.one/Clash/ChinaTelecom.yaml | 83 | direct | 同上（三网 App） |
| 中国移动 ChinaMobile | https://rule.kelee.one/Clash/ChinaMobile.yaml | 38 | direct | 同上 |
| 中国联通 ChinaUnicom | https://rule.kelee.one/Clash/ChinaUnicom.yaml | 34 | direct | 同上 |
| 斗鱼 Douyu | https://rule.kelee.one/Clash/Douyu.yaml | 13 | direct | 同上 |
| 小米 XiaoMi | https://rule.kelee.one/Clash/XiaoMi.yaml | 157 | direct | 同上（条数多，留意误收） |
| 银联 UnionPay | https://rule.kelee.one/Clash/UnionPay.yaml | 16 | direct | 同上（支付类） |

## 可选补：国外流媒体/平台（现靠 geosite/globalmedia 兜底）

| 规则集 | 链接 | 规则数 | 建议 policy | 建议 order |
|---|---|---|---|---|
| Prime Video AmazonPrimeVideo | https://rule.kelee.one/Clash/AmazonPrimeVideo.yaml | 27 | 国外流媒体 | globalmedia(170) 后、cn(171) 前 |
| Apple TV AppleTV | https://rule.kelee.one/Clash/AppleTV.yaml | 9 | 国外流媒体 | 同上 |
| Twitch | https://rule.kelee.one/Clash/Twitch.yaml | 21 | 国外流媒体 | 同上 |
| 巴哈姆特 Bahamut | https://rule.kelee.one/Clash/Bahamut.yaml | 8 | 国外流媒体 | 同上（台湾区） |
| AbemaTV | https://rule.kelee.one/Clash/AbemaTV.yaml | 24 | 国外流媒体 | 同上（日本区） |
| BiliBiliIntl | https://rule.kelee.one/Clash/BiliBiliIntl.yaml | 1 | 国外流媒体 | 同上（仅1条，收益低） |
| Steam | https://rule.kelee.one/Clash/Steam.yaml | 77 | 国外平台 | 同上（下载流量大，留意） |
| Notion | https://rule.kelee.one/Clash/Notion.yaml | 6 | 国外平台 | 同上（张成在用） |

## 不建议补：AI 类（geosite 已覆盖，App 级多为冗余）

Claude(3)/OpenAI(35)/Gemini(13)/Copilot(51) 目录有、链接通，但现配置 geosite openai/anthropic/google-gemini/category-ai-!cn 已走 ai 组，补入只增 IP/UA 条目、遮蔽风险大于收益；真出现 AI 新服务漏走时用 custom/ai-extra.yaml 单加域名更准。

## 说明

- ShuntRules 数据源来自 blackmatrix7/ios_rule_script，与现用 33 个 blackmatrix7 集同源；上表 kelee 域链接与现用 19 个 kelee 集同域同格式，补入无新依赖。
- 目录无：阿里云盘、百度地图、车来了、淘宝/天猫（靠 Alibaba/京东/咸鱼与 geosite:cn）、DeepSeek（国内直连靠 cn）。
- GPT 复核（2026-12-28）：清单不等于实际缺口，补入前按首命中顺序核宽规则遮蔽（窄规则排宽规则前）、国内 App 不整包盲直连逐个验、探活单样本不代表全库健康；order/policy 为建议位，落地时重对。
