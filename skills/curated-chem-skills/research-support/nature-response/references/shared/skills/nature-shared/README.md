# `nature-shared/` - nature-* 技能的共享支持包

这个目录是一个可安装但不应单独触发的支持包。它保存多个 `nature-*` 技能共同依赖的公共定义与参考材料，避免在不同技能目录中重复维护同一套内容。安装整套技能时，它会与其他技能一起被发现和更新。

同级技能会通过 `manifest.yaml` 中的相对路径引用这里的文件，例如：

```yaml
always_load:
  - ./core/reader-workflow.md
```

## 当前内容

| 文件 | 使用方 |
|---|---|
| `core/reader-workflow.md` | `nature-polishing`, `nature-writing` |
| `core/paper-type-taxonomy.md` | `nature-polishing`, `nature-writing` |
| `core/ethics.md` | `nature-polishing`, `nature-writing` |
| `core/terminology-ledger.md` | `nature-polishing`, `nature-writing`, `nature-reader`, `nature-paper2ppt` |
| `journal-formats/nat-comms.md` | `nature-polishing`, `nature-writing` |
| `chemistry/scope-and-routing.md` | `nature-chemistry` 及所有化学任务 |
| `chemistry/evidence-and-reporting.md` | 检索、阅读、写作、统计、作图、审稿、专利等化学任务 |
| `chemistry/safety-and-integrity.md` | 实验、放大、环境与科研诚信检查 |
| `chemistry/nomenclature-and-units.md` | 化学实体、结构、命名、公式、方程与单位一致性 |
| `chemistry/structure-and-characterization.md` | 分子/材料身份、纯度、组成、物相与多技术表征 |
| `chemistry/nmr-and-molecular-spectroscopy.md` | NMR、振动/电子/荧光/手性光谱与 EPR |
| `chemistry/mass-spectrometry-and-separations.md` | 色谱/电泳、质谱、离子淌度、杂质和定量 |
| `chemistry/chromatography-analysis-workflow.md` | 色谱数据索取、自动处理、峰积分、定量、QC、比较与绘图 |
| `chemistry/solid-state-surface-and-microscopy.md` | 衍射/散射、表面谱学、显微、粒径与孔结构 |
| `chemistry/sem-eds-and-ebsd-analysis.md` | SEM 成像与形貌定量、EDS 谱图和 EBSD 晶粒/取向分析 |
| `chemistry/thermal-elemental-and-composition-analysis.md` | 热分析、元素/痕量、水分/挥发分与组成闭合 |
| `chemistry/reactions-kinetics-and-mechanisms.md` | 反应记录、动力学、对照、中间体与竞争机理 |
| `chemistry/analytical-quality-and-metrology.md` | 采样、校准、方法确认、质量控制与测量不确定度 |
| `chemistry/validation-calibration-and-uncertainty.md` | 方法验证、校准模型、检出能力、不确定度与决策规则 |
| `chemistry/computation-and-cheminformatics.md` | 电子结构、分子模拟、化学信息学与化学机器学习 |
| `chemistry/materials-catalysis-and-electrochemistry.md` | 材料、催化、电化学、光化学和能源器件证据 |
| `chemistry/data-and-interoperability.md` | 化学数据标识、格式、溯源、完整性与互操作 |
| `chemistry/authoritative-sources.md` | 化学权威术语、标准、参考数据和试验指南路由 |

## 什么时候把文件放到这里

只有当**两个或更多技能**需要复用同一份内容时，才把文件放入 `nature-shared/`。如果内容只服务于一个技能，应保留在该技能自己的 `static/` 或 `references/` 目录中。

## 什么时候保持技能内局部内容

共享层只放**定义和参考材料**，例如论文类型分类、读者工作流、伦理规则、术语表或化学证据规范。具体技能如何诊断、起草、修改或输出结果，仍应保留在各自的 `static/fragments/` 中。多个技能可以复用同一套化学证据门禁，但在其上执行不同的任务逻辑。

## 与其它技能的关系

`nature-shared/` 不是独立工作流，而是被其他 `nature-*` 技能按需读取的公共依赖包。
