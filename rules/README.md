# 鲸鲸规则库维护

张成的 reka 规则引用与自有修正规则，由鲸鲸维护（2026-12-28 建）。

## 结构

- `upstream.json`：reka 现用规则引用清单（geosite/geoip 内置分类 18 + 外部规则集 76 + custom 6，只记公开 URL）。每条带 `policy`（reka 里走哪个组）与 `order`（2026-12-28 云端配置 rules 行号，增删规则后须重对）。`id` 取自 reka rule-sets 键名，`twitter-2` 等 `-2` 后缀是 reka 内同名冲突自动消歧，不是上游命名；改组名可能使 id 漂移，check.py 查重复。
- `custom/`：自有修正规则，reka 以规则集引用本目录文件（fastly CDN 拉取，地址记在 upstream.json 的 `custom` 段）。
  - `allowlist-direct.yaml` / `allowlist-proxy.yaml`：误杀放行，拆直连/代理两份（旧 `allowlist.yaml` 已停用，保留空文件兼容旧引用）。
  - `reject-extra.yaml`：广告/追踪拦截补充。
  - `ai-extra.yaml`：AI 新服务补充（上游 geosite AI 分类未收录时加）。
  - `cn-direct-extra.yaml`：国内服务直连补充（误走代理时加）。
- `scripts/check.py`：schema/重复校验、探活（原地址与 fastly 镜像分开报，含内容特征抽查防错误页；custom 的 CDN 地址也探）、custom 遮蔽分析（后缀覆盖、geosite 盖 custom、allowlist/reject 同条降提示）。探活分级：reka 拉原地址，原地址失败镜像通也算异常（清单标 `mirror_fallback` 的除外），原地址通镜像失败只提示。geosite 覆盖只比 DOMAIN/DOMAIN-SUFFIX 后缀，keyword/IP 条目不在此查，未报不等于不冗余。
- custom 尚未被 reka 引用，不占真实 `order`：只记 `planned_order` 1–5 相对序 + `referenced: false`（引用时按 slot 插入 rules 并重对真实行号），`policy` 为确切组名：allowlist-direct/cn-direct-extra→direct、allowlist-proxy→proxy、reject-extra→ads、ai-extra→ai。旧 `allowlist` 已停用拆分，标 `deprecated: true`/`planned: false`，无 order/planned_order。

## 来源与许可证

- geosite/geoip：reka 内置分类，源头 MetaCubeX/meta-rules-dat（GPL-3.0）/ v2fly domain-list-community（MIT）。
- blackmatrix7/ios_rule_script（GPL-2.0）：App 级规则集，只引用单文件不复制内容。
- kelee（rule.kelee.one）：模块净化规则，只引用。
- luestr/ShuntRules（补充源，2026-12-28 纳入盯着）：App 级合并规则目录，Clash 链接走 rule.kelee.one；数据源来自 blackmatrix7/ios_rule_script，与现用 blackmatrix7 大量重叠，只作补充源盯更新/缺项补齐，不替换主力；2026-12-28 已按 SHUNTRULES-GAPS 清单全补 22 个进 reka 云端（国内14 direct 插 twitter 后、国外8 窄规则排 globalmedia 前防遮蔽，order 169–193（2026-12-28 遮蔽修复后：appletv 前移至 order 114 在 GEOSITE apple@cn 前、bilibiliintl 前移至 order 137 在 bilibili direct 前，其余顺延重对）），清单记在 upstream.json 的 `supplement_sources`，check.py 每日探活其 README 与代表性 Clash 规则。
- fmz200/wool_scripts：Twitter 规则，只引用；它是唯一 surge-list 格式（其余 classical/yaml），reka 原生支持故保留，format 字段统一命名 `yaml|surge-list`。
- 本目录自有修正规则为张成个人使用整理。

## 优先级

层间：allowlist（放行）> reject-extra > ai-extra / cn-direct-extra > geosite/geoip 大分类与上游规则集（按 upstream.json 的 order）。custom 只做修正，不复制上游全量。

层内（custom 之间，check.py 按此序查遮蔽）：allowlist-direct / allowlist-proxy > reject-extra > ai-extra > cn-direct-extra。同条同时出现在 allowlist 与 reject 时 allowlist 在先生效，reject 那条冗余，只提示不报错。

现配置顺序确认（2026-12-28 实查）：geosite `category-ads-all`（order 107）在 `private`（108）之前——广告分类先于局域网直连，局域网域名若被 ads 分类误收会被拦；目前无实测误伤，保持现状，出现误伤再把 private 提前或加 allowlist-direct。`microsoft@cn`（183）与 `microsoft`（184）同走 direct，@cn 是子集、属冗余但无害，保留以便将来 microsoft 改走代理时国内子集仍直连。

## 零命中口径

零命中指规则集/条目在观察窗口内从未被 reka 命中。check.py 本地无命中数据，只能标记嫌疑（遮蔽、geosite 覆盖）；真零命中要接 reka 规则命中统计，观察窗口至少 14 天（覆盖周末与低频 App），窗口内零命中只标记汇报、不自动删，删前人工确认（低频但关键的规则如支付/银行宁可留）。

## 维护方式

- 每天自动检查（只查不改配置）：上游探活、custom 校验与遮蔽提示；正常静默，异常才报。
- 加规则：张成一句话告诉鲸鲸（如「把 xxx 加 AI」「xxx 被误拦放行」），鲸鲸改 custom 文件、推送、同步云端并验 reka 热重载。
- 改 reka 配置走既有规矩：云端为准、同步云端、验热重载，本地跟随。
- 公开库只放公开规则，绝不放订阅链接、密钥、节点信息。
