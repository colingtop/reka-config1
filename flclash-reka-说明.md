# FlClash 配置（参考 reka）

文件：`flclash-reka.yaml`，45 组 / 53 条规则。结构照 reka：花云主力、ENET 备用，
分流组在前、地区组、机场组、其他页主备成对（香港主→香港备→美国主→美国备……）。
和 reka 的区别：两机场在 FlClash 里各占一个订阅源（proxy-provider），
主备靠订阅源分，不靠节点名里的 IEPL；reka 的 smart 组在 FlClash 用
fallback（主力挂了才切备用）+ url-test（组内选最快）近似。

## 导入（只改两处）

1. 打开 yaml，把 `proxy-providers` 里两条 `example.com` 占位换成
   花云、ENET 的 **Clash 格式**订阅链接（机场后台选 Clash/ClashMeta 那条；
   通用 Base64 订阅 FlClash 读不了）。链接只填手机本地，别发聊天。
2. FlClash → 配置 → 添加 → 文件，选这个 yaml，启用，规则模式启动。
3. 第一次启动会下载规则集和 Geo 数据，等它下完再测。

## 组网（Tailscale）

- 新版 FlClash（0.9.6+）：工具 → Tailscale，设备名填 `flclash-android`，
  临时模式关、接受子网路由开、出口节点选无，启用后启动服务按提示登录。
  配置里故意不写 tailscale 节点，新版由 App 自己接管组网流量。
- 工具 → 核心 → 网络：关掉「绕过私有地址」，不然组网私网流量进不来。
- 先关独立 Tailscale App，安卓只有一个 VPN 槽。
- 配置里 `ts.net` 和 `100.64.0.0/10` 写的是 REJECT 兜底：组网开着时
  App 在规则前接管，不受影响；组网没开时直接拒绝，防止流量漏去代理。
  代价：运营商 CGNAT 的 100.64 段地址也会被拒，一般用不到。
- 旧版 0.8.94 及以下没有 App 内组网：分流照常能用，组网要另加
  `type: tailscale` 节点并删掉上面两条 REJECT 兜底，建议直接升新版。

## 导入后核对（对着屏幕看）

- 每个「主力X/备用X」组里有节点数，空组说明该地区没匹配上节点名，
  把组名发鲸鲸调过滤词，别自己改正则。
- 主力台湾节点实际出口是香港（reka 那边实测过），真台湾出口选备用台湾。
- AI 服务应落日本、Telegram 落新加坡、百度直连、Google 走 Youtube/Proxy。
- 关 Wi-Fi 用移动数据打开家里飞牛组网 IP 后台，通了再试 MagicDNS 域名，
  最后试家里局域网地址（靠 dsm 子网路由）。
- 在家连 Wi-Fi 时家里局域网走直连规则，不绕组网，正常。

## 已知取舍

- 健康检查用 gstatic 204，只测连通，不保证 AI/流媒体解锁。
- 广告拦截默认 REJECT，某个 App 打不开就把该组切 DIRECT。
- 规则集和 Geo 数据走直连下载，首次下载慢或失败时换个网络重试，
  或先开旧代理下完再切过来。
