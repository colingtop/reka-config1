# 车来了去广告（通用版）

一套规则、四端原生格式。单文件不能四端通吃，按你用的 App 选对应链接导入。需开 MITM 并信任 CA；导入后杀车来了清缓存再看首页，信息流素材有缓存。

| App | 导入链接 |
|---|---|
| Surge | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/chelaile/CheLaile.sgmodule |
| Loon | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/chelaile/CheLaile.lpx |
| reka | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/chelaile/CheLaile.rkmod |
| 松鼠 Egern | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/chelaile/CheLaile.yaml |

规则源自 kelee + fmz200 公开模块合并：ad/atrace 域名拦截、adpub/goocity/advert 信息流下发拦截、pic1/adv 素材拦截、infoflow/flowPos 空响应。未逐端实机验证，导入成功不等于生效；到站异常先停用本模块排查。
