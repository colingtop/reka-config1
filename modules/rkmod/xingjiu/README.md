# 杏九 XinG9 — reka .rkmod（37）

来源 https://xingjiu29.github.io/XinG9/ （data/plugins.json，2026-12-28 抓取，站上 generatedAt 2026-12-28T09:05:54Z）。优先 Surge sgmodule（23），无 Surge 用 Loon plugin（14）；18 个另有 QX snippet 已登记变体未转换。全部去广告、R2（MITM+远程JS，拍机堂无JS为MITM+Body改写），未安装，装前看 Import Report。

去重（对现有1097）：净新增App 11 · 同名重复 22 · 同App别名 4；重复的保留杏九版单独目录，不覆盖旧版。

- [3HK去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/3hk.rkmod) · 去广告 · R2 · OK · plugin · 净新增（现有1097无同App）
- [foodpanda去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/foodpanda.rkmod) · 去广告 · R2 · OK · plugin · 净新增（现有1097无同App）
- [亚朵去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/atour.rkmod) · 去广告 · R2 · OK · sgmodule · 同App别名（亚朵开屏(fmz200)）
- [优酷去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/youku.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（优酷(fmz200)+优酷视频去广告(kelee)）
- [华住会去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/h-would-group.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（华住会(fmz200)+华住会去广告(kelee)）
- [大众点评去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/dianping.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（大众点评(fmz200)）
- [大润发优鲜去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/rt-mart.rkmod) · 去广告 · R2 · OK · sgmodule · 净新增（现有1097无同App）
- [大麦去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/damai.rkmod) · 去广告 · R2 · OK · plugin · 同名重复（大麦(fmz200)+大麦去广告(kelee)）
- [天猫去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/tmall.rkmod) · 去广告 · R2 · OK · plugin · 净新增（现有1097无同App）
- [山姆去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/samsclub.rkmod) · 去广告 · R2 · OK · plugin · 同App别名（山姆会员商店(fmz200)）
- [希尔顿荣誉客会去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/hilton.rkmod) · 去广告 · R2 · OK · sgmodule · 同App别名（希尔顿(fmz200)）
- [得物去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/poizon.rkmod) · 去广告 · R2 · OK · plugin · 同名重复（得物(fmz200)+得物去广告(kelee)）
- [必胜客去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/pizzahut.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（必胜客(fmz200)）
- [拍机堂去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/paijitang.rkmod) · 去广告 · R2 · OK · plugin · 净新增（现有1097无同App）
- [挖煤姬去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/meruki.rkmod) · 去广告 · R2 · OK · plugin · 净新增（现有1097无同App）
- [星巴克中国去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/starbucks.rkmod) · 去广告 · R2 · OK · plugin · 净新增（现有1097无同App）
- [汉堡王中国去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/burgerking.rkmod) · 去广告 · R2 · OK · sgmodule · 净新增（现有1097无同App）
- [沃尔玛去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/walmart.rkmod) · 去广告 · R2 · OK · plugin · 同名重复（沃尔玛去广告(kelee)）
- [海底捞去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/haidilao.rkmod) · 去广告 · R2 · OK · plugin · 净新增（现有1097无同App）
- [淘宝去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/taobao.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（淘宝(fmz200)+淘宝去广告(kelee)）
- [猫眼去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/maoyan.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（猫眼(fmz200)）
- [瑞幸咖啡去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/luckincoffee.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（瑞幸咖啡(fmz200)+瑞幸咖啡去广告(kelee)）
- [百度地图去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/baidumap.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（百度地图(fmz200)+百度地图去广告(kelee)）
- [盒马去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/freshippo.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（盒马(fmz200)+盒马去广告(kelee)）
- [知乎去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/zhihu.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（知乎净化(moli-x)+知乎去广告(kelee)）
- [肯德基去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/kfc.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（肯德基(fmz200)）
- [航旅纵横去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/umetrip.rkmod) · 去广告 · R2 · OK · plugin · 同名重复（航旅纵横(fmz200)+航旅纵横去广告(kelee)）
- [菜鸟去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/cainiao.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（菜鸟去广告(kelee)+菜鸟裹裹(fmz200)）
- [锦江荟去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/jin-jiang-hotels.rkmod) · 去广告 · R2 · OK · sgmodule · 净新增（现有1097无同App）
- [阿里巴巴去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/1688.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（阿里巴巴(fmz200)）
- [霸王茶姬去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/chagee.rkmod) · 去广告 · R2 · OK · sgmodule · 同App别名（企迈-QMAI含霸王茶姬(fmz200)）
- [飞猪去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/fliggy.rkmod) · 去广告 · R2 · OK · plugin · 同名重复（飞猪(fmz200)+飞猪旅行去广告(kelee)）
- [首旅如家去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/btg-homeinns.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（首旅如家(fmz200)）
- [麦当劳去广告](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/mcdonalds.rkmod) · 去广告 · R2 · OK · plugin · 同名重复（麦当劳(fmz200)）
- [美团外卖去广告](https://cdn.jsdmirror.com/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/meituan-waimai.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（美团 & 美团外卖(fmz200)）· 2026-12-29 新增 · [fastly](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/meituan-waimai.rkmod) · [源](https://raw.githubusercontent.com/xingjiu29/Meituan-Waimai/main/Meituan%20Waimai.sgmodule)
- [神州租车去广告](https://cdn.jsdmirror.com/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/car-inc.rkmod) · 去广告 · R2 · OK · sgmodule · 净新增（现有无同App）· 2026-12-31 新增 · [fastly](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/car-inc.rkmod) · [源](https://raw.githubusercontent.com/xingjiu29/CAR-Inc./main/CAR%20Inc.sgmodule)
- [小象超市去广告](https://cdn.jsdmirror.com/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/xiaoxiang-supermarket.rkmod) · 去广告 · R2 · OK · sgmodule · 同名重复（小象超市(fmz200)+小象超市去广告(kelee)）· 2026-12-31 新增 · [fastly](https://fastly.jsdelivr.net/gh/colingtop/reka-config1@main/modules/rkmod/xingjiu/xiaoxiang-supermarket.rkmod) · [源](https://raw.githubusercontent.com/xingjiu29/Xiaoxiang-Supermarket/main/Xiaoxiang%20Supermarket.sgmodule)
