# WPS Cookie 抓取+签到（通用版）

一套逻辑、四端原生格式。单文件不能四端通吃，按你用的 App 选对应链接导入。源自 MaYIHEI/paperclip 的 WPS 脚本（抓 `wps_sid` + 每日签到/福利任务），鲸鲸转四端；松鼠版 JS 按 Egern ctx 重写、只抓 cookie。

| App | 导入链接 | 含签到 |
|---|---|---|
| Surge | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/wps/WPS.sgmodule | 每天10:00 |
| Loon | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/wps/WPS.lpx | 每天10:00 |
| reka | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/wps/WPS.rkmod | 每天10:00 |
| 松鼠 Egern | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/wps/WPS.yaml | 仅抓 cookie |

## 抓参说明

1. 导入对应模块并启用；开 MITM，安装并完全信任该 App 的 CA（iOS 设置→通用→关于本机→证书信任设置），通知权限打开。
2. 开该 App 的 VPN，打开 WPS（先确认已登录）→ 进任意活动页：任务中心 / 福利中心「天天领福利」，停留 1 秒。
3. 收到「WPS Cookie 获取成功」通知即抓到；cookie 只存手机本机（`wps_accounts`，按账号去重），不进仓库、不发聊天。
4. 多账号：切换登录后每个号各进一次活动页。
5. 没通知：确认 MITM 域名含 `personal-act.wps.cn`、CA 已完全信任、VPN 是当前 App 占着；杀 WPS 重进活动页。松鼠可先点模块里的「WPS Cookie 自检」。同号未变时脚本静默跳过，没通知不等于失败。
6. 抓成功后可关抓取脚本/MITM 保留签到 cron；登录失效时通知会提示重抓。
7. 在哪个 App 跑签到就在哪个 App 抓参：四端存储互不相通，换 App 必须重抓。

未逐端实机验证，导入成功不等于生效；异常先停用本模块排查。
