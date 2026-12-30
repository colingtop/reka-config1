
<div align="center">

# 🐳 鲸鲸 · reka-config1

**reka 配置 · Surge 专用 · Egern 松鼠 · 分流规则 · 模块仓库 · FlClash**

[![reka](https://img.shields.io/badge/reka-脱敏配置-2563EB?style=flat-square)](https://github.com/colingtop/reka-config1)
[![Rules](https://img.shields.io/badge/外部规则集-76-0891B2?style=flat-square)](https://github.com/colingtop/reka-config1)
[![Modules](https://img.shields.io/badge/现装模块-76-7C3AED?style=flat-square)](https://github.com/colingtop/reka-config1)
[![Catalog](https://img.shields.io/badge/候选模块-1058-EA580C?style=flat-square)](https://github.com/colingtop/reka-config1)
[![FlClash](https://img.shields.io/badge/FlClash-配置参考-16A34A?style=flat-square)](https://github.com/colingtop/reka-config1)
[![Last commit](https://img.shields.io/github/last-commit/colingtop/reka-config1?style=flat-square&label=最近更新)](https://github.com/colingtop/reka-config1/commits)
[![Repo size](https://img.shields.io/github/repo-size/colingtop/reka-config1?style=flat-square&label=仓库大小)](https://github.com/colingtop/reka-config1)

一份持续维护的个人网络配置与规则索引，分享配置结构、分流思路和模块整理成果。

**不提供订阅 · 不分享节点 · 不包含个人凭据**

[快速入口](#quick-start) · [规则仓库](#rules) · [模块仓库](#modules) · [使用方法](#usage) · [安全说明](#security)

</div>

---

> [!IMPORTANT]
> 本仓库提供的是**脱敏配置与公开资源索引**，不是开箱即用的网络服务。
>
> 使用前，请自行准备合法可用的订阅，并在本地填写必要参数。

> [!NOTE]
> 本页统计基准：**2026-12-28**。徽章与统计数字为该日期的维护快照，不代表实时监测结果。

<a id="quick-start"></a>

## 🚀 快速入口

| 我想要…… | 入口 |
| :--- | :--- |
| 查看 reka 配置结构 | [🐳 reka 配置](#reka) |
| 使用 Surge 配置 | [⚡ Surge 专用](./surge/) |
| 使用 Egern 松鼠配置 | [🐿️ egern.yaml](./egern.yaml) |
| 查找分流规则 | [📘 规则仓库](./rules/) |
| 查看现装模块 | [🧩 现装清单](./modules/modules.json) |
| 浏览全部候选模块 | [📚 候选目录](./modules/CATALOG.md) |
| 获取单个模块链接 | [🔗 CDN 链接](./modules/LINKS.md) |
| 查找 `.rkmod` 文件 | [📦 转换仓库](./modules/rkmod/) |
| 查看自制面板 | [📊 自制模块](./modules/custom/) |
| 参考 FlClash 配置 | [🌊 FlClash](#flclash) |
| 判断模块安装风险 | [🛡️ 风险分级](#risk) |

**第一次使用？** 建议先读 [使用方法](#usage)，再看 [安全与脱敏](#security)。

---

<a id="navigation"></a>

## 🧭 目录导航

| 配置与资源 | 使用与维护 |
| :--- | :--- |
| [01 · 仓库概览](#overview) | [07 · 使用方法](#usage) |
| [02 · reka 配置](#reka) | [08 · 安全与脱敏](#security) |
| [03 · 分流规则](#rules) | [09 · 风险分级](#risk) |
| [04 · 模块仓库](#modules) | [10 · 维护方式](#maintenance) |
| [05 · FlClash](#flclash) | [11 · 上游致谢](#credits) |
| [06 · 状态总览](#status) | [12 · 免责声明](#disclaimer) |

---

<a id="overview"></a>

## 01 · 仓库概览

| 🐳 **reka 配置** | 📘 **分流规则** |
| :--- | :--- |
| 约 42 个策略组，规则模式。保留策略、规则与 DNS 结构。 | 76 集外部规则，18 个内置分类，6 项自有修正。 |
| [查看配置说明 →](#reka) | [进入规则仓库 →](./rules/) |
| 🧩 **模块仓库** | 🌊 **FlClash** |
| 76 个现装模块，1,058 个候选模块，提供独立链接与格式转换。 | 45 个策略组，53 条规则，主备双订阅源占位。 |
| [进入模块仓库 →](./modules/) | [查看配置说明 →](#flclash) |

### 资源定位

- **配置**：分享结构与思路，不分享个人网络资源。
- **规则**：维护来源、策略映射、匹配顺序与自有修正。
- **模块**：区分现装清单、候选目录与转换产物。
- **工具**：提供规则检查、模块转换及相关报告。

### 仓库目录

| 目录 | 内容 | 入口 |
| :--- | :--- | :--- |
| 根目录 | reka 脱敏配置、FlClash 配置 | [reka 配置](#reka) · [FlClash](#flclash) |
| `rules/` | 规则库：76 集外部规则 + 18 内置分类 + 6 自有修正 | [规则目录](./rules/) |
| `modules/` | 模块库：现装清单、1058 候选、独立链接、自制面板 | [模块目录](./modules/) |
| `modules/rkmod/` | 1058 个 `.rkmod` 转换产物，按上游库分类 | [转换库](./modules/rkmod/) |
| `modules/links/` | 候选模块按分类的单独 CDN 链接 | [链接清单](./modules/LINKS.md) |

---

<a id="reka"></a>

## 02 · 🐳 reka 配置

以日常使用的活跃云端配置为基础，公开经过脱敏的配置结构。

- 脱敏配置：[`Eslf自用.yaml`](./Eslf自用.yaml)
- FlClash：[`flclash-reka.yaml`](./flclash-reka.yaml) · [说明](./flclash-reka-说明.md)

| 项目 | 说明 |
| :--- | :--- |
| 运行模式 | 规则模式 |
| 策略组 | 约 42 个 |
| 分流规则 | 外部规则集、内置分类、自有修正 |
| DNS | 保留配置结构 |
| 订阅导入 | 已移除，需自行填写 |
| 个人密钥 | 已移除 |
| 配置基准 | 活跃云端配置 |

### 公开版保留什么？

- 策略组定义与分流关系。
- 规则组织方式与匹配顺序。
- DNS 等基础配置结构。
- 可公开的第三方资源引用。

### 公开版删除什么？

- `imports` 与 `subscriptions`。
- 个人订阅、节点信息与密钥。
- 其他涉及身份认证或个人环境的敏感值。

> [!TIP]
> 把公开版当作配置模板，而不是完整备份。
> 请在自己的私有副本中补齐订阅，并核对策略组引用。

---

<a id="rules"></a>

## 03 · 📘 分流规则

[![External](https://img.shields.io/badge/外部规则-76-2563EB?style=flat-square)](https://github.com/colingtop/reka-config1)
[![Built-in](https://img.shields.io/badge/内置分类-18-0891B2?style=flat-square)](https://github.com/colingtop/reka-config1)
[![Custom](https://img.shields.io/badge/自有修正-6-16A34A?style=flat-square)](https://github.com/colingtop/reka-config1)

**[浏览规则目录 →](./rules/)**

### 规则组成

| 类型 | 数量 | 用途 |
| :--- | ---: | :--- |
| 外部规则集 | 76 | 引用公开上游规则 |
| `geosite` / `geoip` | 18 | 使用内置分类 |
| `custom` | 6 | 补充或修正分流行为 |

### 自有修正

[查看 custom 目录 →](./rules/custom/)

| 名称 | 用途 |
| :--- | :--- |
| `allowlist-direct` | 直连白名单 |
| `allowlist-proxy` | 代理白名单 |
| `reject-extra` | 补充拒绝规则 |
| `ai-extra` | 补充 AI 服务分流 |
| `cn-direct-extra` | 补充国内直连规则 |
| `allowlist` | 旧版白名单，已停用 |

旧版 `allowlist` 已拆分为直连与代理两类，不建议继续引用。

### 规则管理

| 文件 | 作用 |
| :--- | :--- |
| [upstream.json](./rules/upstream.json) | 记录来源、`policy` 与 `order` |
| [check.py](./rules/scripts/check.py) | 每日探活与规则遮蔽分析 |
| [custom/](./rules/custom/) | 自有规则修正 |

检查脚本**只查不改**，不会自动调整策略或规则顺序。

2026-12-28 已完成补充源 `luestr/ShuntRules` 的 22 集补全。

> [!NOTE]
> 规则库引用上游公开 URL，不复制上游全量规则。
> 上游内容变化可能影响实际分流结果。

---

<a id="modules"></a>

## 04 · 🧩 模块仓库

[![Installed](https://img.shields.io/badge/现装-76-2563EB?style=flat-square)](https://github.com/colingtop/reka-config1)
[![Enabled](https://img.shields.io/badge/启用-55-16A34A?style=flat-square)](https://github.com/colingtop/reka-config1)
[![Disabled](https://img.shields.io/badge/禁用-21-64748B?style=flat-square)](https://github.com/colingtop/reka-config1)
[![Candidates](https://img.shields.io/badge/候选-1058-7C3AED?style=flat-square)](https://github.com/colingtop/reka-config1)

### 分类入口

| 🧩 **现装清单** | 📚 **候选目录** |
| :--- | :--- |
| 当前环境的模块清单与启用状态。 | 汇总 5 个公开上游，去重后共 1,058 个候选。 |
| [查看清单 →](./modules/modules.json) | [浏览目录 →](./modules/CATALOG.md) |
| 🔗 **独立链接** | 📦 **格式转换** |
| 按分类整理，每个模块提供独立 CDN 链接。 | 按上游仓库分类的 `.rkmod` 转换产物。 |
| [查看链接 →](./modules/LINKS.md) | [浏览文件 →](./modules/rkmod/) |
| 📊 **自制面板** | 📝 **转换报告** |
| 电信话费流量、reka 流量与健康面板。 | 查看转换结果、警告及明细。 |
| [进入 custom →](./modules/custom/) | [查看报告 →](./modules/rkmod-report.json) |

<a id="installed"></a>

### 4.1 现装模块

当前清单共 **76 个**，其中启用 **55 个**，禁用 **21 个**。

| 分类 | 数量 |
| :--- | ---: |
| 🚫 去广告 | 30 |
| 🛠️ 功能增强 | 8 |
| 🧹 净化 | 25 |
| 🧰 工具 | 13 |
| **合计** | **76** |

[查看 modules.json →](./modules/modules.json)

自制面板位于 [modules/custom/](./modules/custom/)：

- 电信话费流量面板
- reka 流量面板
- reka 健康面板

面板所需的个人参数请在本地配置，不随公开仓库发布。

<a id="catalog"></a>

### 4.2 候选模块

从 5 个公开上游整理并去重，共 **1,058 个候选**。

| 分类 | 数量 |
| :--- | ---: |
| 🚫 去广告 | 942 |
| 🛠️ 功能增强 | 51 |
| 🧰 工具 | 37 |
| 🔓 解锁 | 22 |
| 🔐 凭据获取 | 4 |
| 📅 签到任务 | 2 |
| **合计** | **1,058** |

其中 **25 个**与现装清单匹配。

候选库只负责登记，不执行安装。匹配数量不等于新增安装数量。

[📚 阅读版](./modules/CATALOG.md) · [📄 JSON 索引](./modules/catalog.json)

<a id="links"></a>

### 4.3 模块链接

| 入口 | 内容 |
| :--- | :--- |
| [LINKS.md](./modules/LINKS.md) | 分类导航与独立链接 |
| [links/](./modules/links/) | 按分类整理的链接目录 |
| [links.txt](./modules/links.txt) | 全量纯文本清单 |
| [links.json](./modules/links.json) | 全量结构化清单 |

按分类直达（每模块单独链接）：

| 分类 | 数量 | 入口 |
| :--- | ---: | :--- |
| 🚫 去广告 | 942 | [links/去广告.md](./modules/links/去广告.md) |
| 🛠️ 功能增强 | 51 | [links/功能增强.md](./modules/links/功能增强.md) |
| 🧰 工具 | 37 | [links/工具.md](./modules/links/工具.md) |
| 🔓 解锁 | 22 | [links/解锁.md](./modules/links/解锁.md) |
| 🔐 凭据获取 | 4 | [links/凭据获取.md](./modules/links/凭据获取.md) |
| 📅 签到任务 | 2 | [links/签到任务.md](./modules/links/签到任务.md) |

推荐优先使用 **jsDelivr CDN**。

部分网络环境下，`raw.githubusercontent.com` 可能无法直接访问。

> [!WARNING]
> 链接可访问不代表内容安全。远程资源可能随上游更新而变化。
> 请先核对来源与权限，不要批量导入整份清单。

<a id="rkmod"></a>

### 4.4 RKMOD 转换库

已将 **1,058 个候选模块**转换为 `.rkmod`，按上游仓库分类整理。

| 上游 | 数量 |
| :--- | ---: |
| [kelee · 可莉](./modules/rkmod/kelee/) | 274 |
| [fmz200 · 奶思](./modules/rkmod/fmz200/) | 717 |
| [Moli-X](./modules/rkmod/moli-x/) | 45 |
| [Sparkle](./modules/rkmod/sparkle/) | 15 |
| [Maasea](./modules/rkmod/maasea/) | 7 |
| **合计** | **1,058** |

| 转换状态 | 数量 | 说明 |
| :--- | ---: | :--- |
| 🟢 `OK` | 1,007 | 转换未报告警告 |
| 🟡 `WARN` | 51 | 存在需人工核对的警告 |

[📦 转换文件](./modules/rkmod/) · [📝 转换报告](./modules/rkmod-report.json) · [⚙️ 转换工具](./modules/scripts/convert.py)

**转换成功 ≠ 功能正常 ≠ 安全可信。**

安装前请阅读客户端的 Import Report（导入报告），尤其是涉及 MITM、远程脚本与定时任务的模块。

---

<a id="flclash"></a>

## 05 · 🌊 FlClash

参考 reka 的分流结构整理，适合希望在不同客户端保持相近策略习惯的用户。

| 项目 | 说明 |
| :--- | :--- |
| 策略组 | 45 个 |
| 规则 | 53 条 |
| 订阅源 | 主力 / 备用 |
| 占位域名 | `example.com` |
| 订阅格式 | Clash 格式 |
| 组网说明 | Tailscale |
| 内置支持 | FlClash 0.9.6+ |

### 使用前准备

1. 准备自己的 Clash 格式订阅。
2. 将主力、备用订阅源的占位地址替换为自己的地址。
3. 检查策略组与订阅源之间的引用关系。
4. 导入配置，验证 DNS、分流与网络连接。

FlClash 0.9.6 及以上版本已内置 Tailscale，可按组网说明配置。

> `example.com` 仅用于占位，不提供实际订阅服务。

---

<a id="status"></a>

## 06 · 📊 状态总览

| 项目 | 状态 | 说明 |
| :--- | :--- | :--- |
| reka | ![Sanitized](https://img.shields.io/badge/已脱敏-16A34A?style=flat-square) | 保留结构 |
| 规则检查 | ![Daily](https://img.shields.io/badge/每日检查-2563EB?style=flat-square) | 只查不改 |
| 现装清单 | ![Installed](https://img.shields.io/badge/76_个-7C3AED?style=flat-square) | 启用 55 个 |
| 候选目录 | ![Catalog](https://img.shields.io/badge/1058_个-0891B2?style=flat-square) | 去重登记 |
| RKMOD | ![Converted](https://img.shields.io/badge/已转换-16A34A?style=flat-square) | 51 个警告 |
| FlClash | ![Template](https://img.shields.io/badge/配置模板-2563EB?style=flat-square) | 需填订阅 |
| 敏感信息 | ![Private](https://img.shields.io/badge/禁止提交-DC2626?style=flat-square) | 仅限本地 |

以上为维护快照，不表示第三方服务当前可用，也不构成安全认证。

---

<a id="usage"></a>

## 07 · 📖 使用方法

### 使用 reka 配置

1. 获取公开版配置，保存为自己的私有副本。
2. 根据客户端要求补充 `imports` 与 `subscriptions`。
3. 填入自己的订阅，检查策略组名称及引用。
4. 核对规则顺序、DNS 与默认策略。
5. 备份原配置，再导入并验证。

### 使用分流规则

1. 打开 [规则目录](./rules/)，选择需要的规则集。
2. 参考 [upstream.json](./rules/upstream.json) 中的策略与顺序。
3. 根据自己的策略组名称调整映射。
4. 按需添加 [自有修正](./rules/custom/)，检查规则遮蔽情况。

### 使用模块

1. 在 [候选目录](./modules/CATALOG.md) 中选择模块。
2. 查看 [风险分级](#risk)，核对原始上游与用途。
3. 从 [链接目录](./modules/LINKS.md) 或 [转换仓库](./modules/rkmod/) 获取所需资源。
4. 阅读 Import Report，检查脚本、权限与作用范围。
5. 单独测试，确认没有冲突后再决定是否长期启用。

> [!TIP]
> 每次只调整少量配置。保留可回滚的版本，出现异常时更容易定位问题。

---

<a id="security"></a>

## 08 · 🔒 安全与脱敏

**公开仓库只保存可公开的信息。个人配置与认证数据必须留在私有环境。**

| 内容 | 公开策略 |
| :--- | :--- |
| 配置结构、策略组 | ✅ 可以公开 |
| 分流规则、自有修正 | ✅ 可以公开 |
| 第三方公开来源链接 | ✅ 可以登记 |
| 订阅链接、节点信息 | ❌ 禁止提交 |
| 密钥、Token、Cookie | ❌ 禁止提交 |
| 模块个人参数值 | ❌ 禁止提交 |
| 抓包凭据、认证数据 | ❌ 禁止提交 |

### 提交前检查

- [ ] 已移除真实订阅地址与节点信息。
- [ ] 已清除密钥、Token、Cookie 及认证请求头。
- [ ] 已移除模块个人参数值与抓包凭据。
- [ ] 已检查 URL 查询参数、日志、截图和导出文件。
- [ ] 第三方来源仅登记公开链接，不包含私人访问凭据。
- [ ] 已检查本次提交差异，确认没有意外带入敏感内容。

如发现凭据误传，请立即撤销或轮换相关凭据。仅删除当前文件并不能消除历史泄露风险。

---

<a id="risk"></a>

## 09 · 🛡️ 风险分级

以下分级覆盖 **1,058 个候选模块**，用于安装前筛选。

| 等级 | 数量 | 建议 |
| :--- | ---: | :--- |
| 🟡 **R2 · 中风险** | 1,027 | 审查后按需安装 |
| 🟠 **R3 · 高风险** | 9 | 隔离测试，谨慎安装 |
| 🔴 **R4 · 极高风险** | 22 | 仅登记，不推荐安装 |

### 🟡 R2 · 中风险

多涉及 MITM 或远程 JavaScript。

安装前检查域名范围、脚本来源、请求修改行为及导入报告。

### 🟠 R3 · 高风险

涉及 Cookie / Token 获取、签到定时任务等敏感行为。

可能接触账户凭据或执行后台请求。建议隔离环境，避免使用重要账户。

### 🔴 R4 · 极高风险

涉及 VIP、解锁等功能。

仅作为来源与分类记录，不推荐安装。请尊重服务条款及相关权益。

> [!CAUTION]
> 风险分级不是安全承诺。模块类别、转换状态与风险等级是三个不同维度。
> 即使转换结果为 `OK`，也不代表可以放心安装。

---

<a id="maintenance"></a>

## 10 · 🔧 维护方式

### 配置同步

**活跃云端配置是唯一准绳，本地配置跟随同步。**

每次配置变更均需完成以下流程：

1. 核对当前活跃云端配置。
2. 完成修改并同步到云端。
3. 验证客户端热重载与实际分流表现。
4. 同步本地副本，脱敏后再更新公开仓库。

### 规则与模块维护

| 项目 | 维护方式 |
| :--- | :--- |
| 规则来源 | 维护公开 URL、策略与顺序 |
| 规则检查 | 每日探活、遮蔽分析，不自动改写 |
| 现装模块 | 跟随实际安装与启用状态 |
| 候选目录 | 汇总上游、去重、分类登记 |
| 转换产物 | 使用转换器生成并保留报告 |
| 公开配置 | 同步后脱敏，核对变更内容 |

### 更新记录

| 日期 | 变更 |
| :--- | :--- |
| 2026-12-28 | 规则库建成：76 集外部规则 + ShuntRules 补 22 集；模块候选库 1058 登记并转换 `.rkmod`；FlClash 配置参考 reka 整理 |

后续变更按日期追加一行，只记结构与数量变化，不记个人配置细节。

发现失效链接、分类错误或兼容性问题，欢迎提交 [Issue](https://github.com/colingtop/reka-config1/issues)。

请附上客户端版本、问题描述与脱敏后的复现信息，不要上传完整私人配置。

---

<a id="credits"></a>

## 11 · 🙏 上游致谢

感谢以下公开项目及维护者的持续贡献。

### 分流规则来源

| 上游 | 用途 |
| :--- | :--- |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | 分流规则 |
| [kelee · 可莉](https://github.com/fkingikelee/fkikelee) | 规则与资源 |
| [luestr/ShuntRules](https://github.com/luestr/ShuntRules) | 补充分流规则 |
| [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) | 规则与脚本资源 |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | 地理与域名分类数据 |

### 模块来源

| 上游 | 候选数量 |
| :--- | ---: |
| [fkingikelee/fkikelee](https://github.com/fkingikelee/fkikelee) | 274 |
| [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) | 717 |
| [Moli-X/Resources](https://github.com/Moli-X/Resources) | 45 |
| [kokoryh/Sparkle](https://github.com/kokoryh/Sparkle) | 15 |
| [Maasea/sgmodule](https://github.com/Maasea/sgmodule) | 7 |

### 许可证提醒

- 第三方规则、脚本与模块的权利归各自作者所有。
- 使用、修改与分发前，请阅读对应上游的许可证及使用说明。
- 来源登记、格式转换或 CDN 引用不改变原有授权条件。
- 公开可访问不等于允许任意复制、修改或再分发。
- 本仓库自有内容的授权范围以仓库实际许可证声明为准。

如有署名、授权或收录问题，请通过 [Issues](https://github.com/colingtop/reka-config1/issues) 联系维护者。

---

<a id="disclaimer"></a>

## 12 · 📌 免责声明

本仓库用于个人配置整理、技术交流与学习参考。

- 不提供网络订阅、代理节点或账户凭据。
- 不保证第三方资源持续可用、准确、安全或兼容。
- 不对上游内容及其后续变化作出担保。
- 请遵守所在地法律法规、软件许可及相关服务条款。
- 使用者应自行审查配置与脚本，并承担相应使用风险。

请谨慎启用 MITM、远程脚本及涉及账户认证的功能。

---

<div align="center">

**🐳 保持配置清晰，也让敏感信息留在本地。**

[返回顶部](#quick-start) · [仓库首页](https://github.com/colingtop/reka-config1) · [反馈问题](https://github.com/colingtop/reka-config1/issues)

</div>

---

<a id="pending-paths"></a>
