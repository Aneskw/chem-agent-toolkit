# ChemClaw

Source: [InternScience/ChemClaw](https://github.com/InternScience/ChemClaw) · `58c9efc72886af6ef9356c14387fb36e9432d597`.

13 skill packages. Source attribution and license terms travel with each package.

| Skill | Use |
| --- | --- |
| [boron-nmr-predict](boron-nmr-predict/SKILL.md) | Predict 11B (boron-11) NMR chemical shift for boron-containing molecules using a local CPU inference pipeline. Use when the user asks to predict boron NMR or 11B chemical shift and provides a molecule such as a SMILES string. The skill can download model weights from Hugging Face on first use,... |
| [chemical-file-converter](chemical-file-converter/SKILL.md) | 化学文件格式转换工具。支持 .xyz, .gjf (Gaussian), .mol, .sdf, .pdb, .mol2 等格式互转。使用 Open Babel 或 RDKit 进行转换。当用户提供化学文件并要求转换格式、生成不同格式的文件、或提到文件转换时触发。 |
| [geometry-optimizer](geometry-optimizer/SKILL.md) | 使用半经验方法 (xTB) 对分子三维结构进行几何优化，支持 SMILES 自动转 3D、XYZ 文件输入，输出优化后坐标、能量、收敛状态。 |
| [gjf-to-xyz](gjf-to-xyz/SKILL.md) | Convert Gaussian gjf input files to XYZ format. 将Gaussian gjf输入文件转换为XYZ格式。 Use when agent needs to convert molecular structure files from Gaussian input format (.gjf) to XYZ format for visualization or use with other computational chemistry software.... |
| [literature-parsing](literature-parsing/SKILL.md) | 将 PDF 文献转换为 Markdown 文件，并提取所有图表图片。使用 MinerU (opendatalab) 进行工业级高质量解析。 |
| [md-vib-spectra-simulation](md-vib-spectra-simulation/SKILL.md) | Compute vibrational spectra from MD trajectory — power spectrum (velocity autocorrelation) or IR (dipole autocorrelation) via MLatom. |
| [mineru-pdf-converter](mineru-pdf-converter/SKILL.md) | Convert PDF files to Markdown using MinerU API. 使用MinerU API将PDF文件转换为Markdown格式。 Use when Kimi needs to extract structured text, images, tables, and formulas from PDF documents while preserving document layout and formatting. 适用于需要提取结构化文本、图片、表格和公式并保留文档布局的场景。 Supports batch conversion and outputs... |
| [mol-2d-viewer](mol-2d-viewer/SKILL.md) | 将 SMILES 或化学名称转换为分子 2D 结构图。支持普通分子和聚合物 2D 结构绘制。 |
| [mol-3d-viewer](mol-3d-viewer/SKILL.md) | 将 SMILES 或化学名称转换为分子 3D 结构。支持生成 SDF 文件、3D 分子图片和可交互 HTML 网页（可旋转观察）。 |
| [mol-image-to-smiles](mol-image-to-smiles/SKILL.md) | 将分子结构图片转换为 SMILES 字符串。使用 DECIMER 和 MolNextR 模型进行图像识别。 |
| [mol-paper-renderer](mol-paper-renderer/SKILL.md) | 论文级分子渲染工具。使用 xyzrender 生成出版质量的 SVG、PNG、PDF 和 GIF 动画。支持过渡态、非共价相互作用、分子轨道、晶体结构等高级功能。 |
| [ms-spectra-simulation](ms-spectra-simulation/SKILL.md) | Predict and visualize MS/MS spectra from a single SMILES using the fioRa online app. Use when the user wants a mass spectrum, MGF/MSP output, or a plotted stick spectrum from SMILES, with optional custom Name, precursor type, collision energy, and instrument settings. |
| [nmr-prediction](nmr-prediction/SKILL.md) | Predict liquid-phase ¹H and ¹³C NMR chemical shifts from a SMILES string using NMRNet (deep learning, SE(3)-Transformer). Outputs per-atom shift values (ppm) and Lorentzian-broadened spectrum PNG files. |
