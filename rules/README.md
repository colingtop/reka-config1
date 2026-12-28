# 鲸鲸规则库维护

张成的 reka 规则引用与自有修正规则，由鲸鲸维护（2026-12-28 建）。

## 结构

- `upstream.json`：reka 现用规则引用清单（geosite/geoip 内置分类 + 54 个外部规则集，只记公开 URL 与更新间隔）。
- `custom/`：自有修正规则，reka 以规则集引用本目录文件（CDN 拉取）。
  - `ai-extra.yaml`：AI 新服务补充（上游 geosite AI 分类未收录时加）。
  - `cn-direct-extra.yaml`：国内服务直连补充（误走代理时加）。
  - `reject-extra.yaml`：广告/追踪拦截补充。
  - `allowlist.yaml`：误杀放行（被广告规则误拦的域名）。
- `scripts/check.py`：探活上游链接、校验 custom YAML、提示零命中/遮蔽风险。

## 来源与许可证

- geosite/geoip：reka 内置分类，源头 MetaCubeX/meta-rules-dat（GPL-3.0）/ v2fly domain-list-community（MIT）。
- blackmatrix7/ios_rule_script（GPL-2.0）：App 级规则集，只引用单文件不复制内容。
- kelee（rule.kelee.one）：模块净化规则，只引用。
- fmz200/wool_scripts：Twitter 规则，只引用。
- 本目录自有修正规则为张成个人使用整理。

## 优先级（reka 引用顺序）

allowlist（放行）> reject-extra > ai-extra / cn-direct-extra > 上游规则集 > geosite/geoip 大分类。custom 只做修正，不复制上游全量。

## 维护方式

- 每天 09:30 自动检查（只查不改配置）：上游链接探活、custom YAML 校验；正常静默，异常才报。
- 加规则：张成一句话告诉鲸鲸（如「把 xxx 加 AI」「xxx 被误拦放行」），鲸鲸改 custom 文件、推送、同步云端并验 reka 热重载。
- 改 reka 配置走既有规矩：云端为准、同步云端、验热重载，本地跟随。
- 公开库只放公开规则，绝不放订阅链接、密钥、节点信息。
