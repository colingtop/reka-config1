# 萤石云签到抓参（通用版·待确认接口）

一套逻辑、四端原生格式。**公开源未找到可靠萤石云签到接口**（只有开放平台 open.ys7.com 与 ezvizlife 域名），本版不编接口：只抓疑似登录凭据存手机本机，定时只提醒，**不能自动签到**。手动签到时抓包确认真实请求后，再升级自动签到。

| App | 导入链接 |
|---|---|
| Surge | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/ezviz/Ezviz.sgmodule |
| Loon | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/ezviz/Ezviz.lpx |
| reka | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/ezviz/Ezviz.rkmod |
| 松鼠 Egern | https://raw.githubusercontent.com/colingtop/reka-config1/main/modules/universal/ezviz/Ezviz.yaml |

## 抓参步骤
1. 导入对应模块启用；开 MITM，安装并完全信任该 App 的 CA，通知权限打开。
2. 开该 App 的 VPN，打开萤石云（已登录）→ 我的/任务/签到页停留几秒，手动点一次签到。
3. 收到「已抓到疑似登录凭据」即抓到字段名（通知不显明文）；凭据只存本机 `ezviz_capture`，不进仓库、不发聊天。
4. 没通知：确认 MITM 含 `*.ys7.com`/`*.ezvizlife.com`、CA 完全信任、当前 VPN 是该 App；证书固定可能抓不到，那就停用别硬试。
5. 每天10:00检查：没抓参提醒抓参，已抓参仅周一提醒接口待确认，不联网不重放。
6. 在哪个 App 用就在哪个 App 抓，四端存储不互通。

未逐端实机验证，导入成功不等于生效；异常先停用排查。凭据权限可能超出签到，抓完可关抓取/MITM。
