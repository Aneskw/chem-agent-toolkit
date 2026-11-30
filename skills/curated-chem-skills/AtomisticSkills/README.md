# AtomisticSkills

Source: [learningmatter-mit/AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills) · `0aee5ec716616344a5420af74a6c43cf92fdc9ce`.

119 skill packages. Source attribution and license terms travel with each package.

| Skill | Use |
| --- | --- |
| [general-fair-data-review](general-fair-data-review/SKILL.md) | Review a manuscript or code repository for FAIR data compliance (Findable, Accessible, Interoperable, Reusable), producing a structured report with pass/fail per principle and actionable remediation steps. |
| [general-peer-review](general-peer-review/SKILL.md) | Act as a reviewer to critically review research plans, manuscripts, or task summaries, pointing out missing baselines, statistical flaws, and weak assumptions. |
| [chem-bond-dissociation](chem-bond-dissociation/SKILL.md) | Calculate homolytic and heterolytic bond dissociation energies (BDEs) for all single bonds in a molecule using MLIPs with RDKit fragmentation. |
| [chem-conformer-search](chem-conformer-search/SKILL.md) | Generate molecular conformers with RDKit ETKDG, relax with MLIPs, and rank by energy with Boltzmann weighting. |
| [chem-db-mof](chem-db-mof/SKILL.md) | Query multiple MOF databases (QMOF via MPContribs; ARC-MOF DB7/Majumdar et al. via Materials Cloud) and download CIF structures with optional element or identifier filters. |
| [chem-db-qmof](chem-db-qmof/SKILL.md) | Query the Quantum MOF (QMOF) database via Materials Project's MPContribs platform for DFT-computed properties (bandgap) and optimized crystal structures of Metal-Organic Frameworks. |
| [chem-dft-orca-advanced-calculation](chem-dft-orca-advanced-calculation/SKILL.md) | Write and run custom ORCA input files for advanced electronic structure methods or settings not available through the SCINE wrapper, including multi-reference methods, excited states, relativistic effects, advanced SCF, NMR/EPR, and more. |
| [chem-dft-orca-optimization](chem-dft-orca-optimization/SKILL.md) | Run DFT geometry optimization (minimization or TS search) on a molecular structure using ORCA via SCINE/ReaDuct wrapper. |
| [chem-dft-orca-singlepoint](chem-dft-orca-singlepoint/SKILL.md) | Run a DFT or Coupled Cluster single-point energy calculation (with optional gradients/Hessian) on a molecular structure with ORCA through SCINE wrapper. |
| [chem-docking-void](chem-docking-void/SKILL.md) | Dock small-molecule guests into a porous host material using the VOID library (Voronoi Clustering), generating multiple 3D conformers with RDKit and ranking generated complexes. |
| [chem-hazard-toxicity](chem-hazard-toxicity/SKILL.md) | Extract explicit safety warnings, GHS classifications, LD50 toxicity profiles, and acute oral toxicity triage from PubChem PUG VIEW. |
| [chem-irc-verification](chem-irc-verification/SKILL.md) | Verify non-periodic molecular TS connectivity with forward/reverse IRC using endpoint connectivity and RMSD checks. |
| [chem-msms-predict](chem-msms-predict/SKILL.md) | Predict LC-MS/MS (MS2, tandem mass spectra) from SMILES via ICEBERG, a two-stage deep neural network. Outputs predicted m/z vs intensity spectrum, fragment ion SMILES, and a spectrum plot. |
| [chem-neb-barrier](chem-neb-barrier/SKILL.md) | Calculate activation barrier using Nudged Elastic Band (NEB) method with MLIPs. |
| [chem-nmr-analysis](chem-nmr-analysis/SKILL.md) | Scripts for Wasserstein deconvolution of 1H NMR mixture spectra against reference spectra, reaction product prediction, time-series kinetics, and spectral plotting. |
| [chem-nmr-predict](chem-nmr-predict/SKILL.md) | Predict 1H NMR spectra from SMILES strings via NMRdb.org SPINUS neural network prediction and nmrsim quantum mechanical spin simulation. |
| [chem-react-ot](chem-react-ot/SKILL.md) | Generate transition state structures for chemical reactions using React-OT. |
| [chem-similarity-search](chem-similarity-search/SKILL.md) | Find structurally similar chemical compounds using PubChem's 2D fast similarity engine via the PUG-REST API. |
| [chem-solution-md](chem-solution-md/SKILL.md) | Set up and run molecular dynamics simulations of molecules in explicit solvent boxes using Packmol for box construction and MLIPs for dynamics. |
| [chem-sorption-gcmc](chem-sorption-gcmc/SKILL.md) | Calculates gas adsorption isotherms via BVT/GCMC Monte Carlo simulations in a porous framework using MLIP. |
| [chem-sorption-relax](chem-sorption-relax/SKILL.md) | Prepares supercells for porous frameworks based on minimum interplanar distance and relaxes them using standard MLIP relaxation tools. |
| [chem-sorption-widom](chem-sorption-widom/SKILL.md) | Calculates Henry coefficient and heat of adsorption for a gas in a porous framework using Widom insertion with any supported MLIP. |
| [chem-spectrum-matcher](chem-spectrum-matcher/SKILL.md) | Match an experimental spectrum (1H NMR, 13C NMR, IR) against predicted or database reference spectra for candidate ranking and structure confirmation. Supports local catalog lookup, public database fallback, and pluggable similarity metrics. |
| [chem-thermochemistry](chem-thermochemistry/SKILL.md) | Compute gas-phase thermodynamic quantities (H, S, G) and reaction thermochemistry (ΔH, ΔS, ΔG) using MLIPs with the ideal-gas/rigid-rotor/harmonic-oscillator approximation. |
| [chem-ts-optimization](chem-ts-optimization/SKILL.md) | Optimize non-periodic molecular TS guesses and verify first-order saddle point from vibrational modes. |
| [chem-vibration](chem-vibration/SKILL.md) | Calculate vibrational frequencies, normal modes, zero-point energy, and IR spectra of molecules and clusters using MLIPs. |
| [drug-admet-prediction](drug-admet-prediction/SKILL.md) | Compute RDKit physicochemical descriptors and rule-based drug-likeness heuristics (Ro5, Veber, QED) from SMILES. |
| [drug-binding-site-definition](drug-binding-site-definition/SKILL.md) | Define a docking search box (center coordinates + box dimensions in Angstroms) from a co-crystal ligand, binding-site residues, or a saved JSON specification. Use this skill whenever the user mentions binding site, docking box, search box, grid box, active site definition, or pocket definition,... |
| [drug-bioactivity-assay](drug-bioactivity-assay/SKILL.md) | Fetch biological assays and target proteins a chemical has been tested against via PubChem. |
| [drug-complex-system-builder](drug-complex-system-builder/SKILL.md) | Build a solvated, charge-neutralized protein-ligand complex for OpenMM molecular dynamics simulation. Combines a prepared receptor PDB and ligand SDF, parameterizes the ligand with OpenFF Sage or GAFF (AM1-BCC charges), applies Amber ff14SB to the protein, solvates with explicit water, and adds... |
| [drug-db-chembl](drug-db-chembl/SKILL.md) | Query ChEMBL web services for targets, molecules, and curated bioactivity measurements (IC50, Ki, EC50, etc.). |
| [drug-db-pdb](drug-db-pdb/SKILL.md) | Search, filter, and retrieve macromolecular structures from the RCSB Protein Data Bank (PDB), including metadata, bound ligands, and optional coordinate/validation downloads. |
| [drug-db-pubchem](drug-db-pubchem/SKILL.md) | Query PubChem via PUG-REST to retrieve CIDs, computed properties, synonyms, and 2D/3D SDF structures. |
| [drug-docking-vina](drug-docking-vina/SKILL.md) | Dock small-molecule ligands into a protein receptor using AutoDock Vina (Python API) and save ranked poses + docking metadata for reproducible virtual screening. |
| [drug-ligand-prep](drug-ligand-prep/SKILL.md) | Prepare small-molecule ligands for docking and analysis via optional state enumeration, 3D conformer generation, MMFF/UFF minimization, and export to SDF + AutoDock PDBQT. |
| [drug-mmpbsa-gbsa](drug-mmpbsa-gbsa/SKILL.md) | Compute single-trajectory MM-GBSA and / or MM-PBSA binding free energy estimates from a protein-ligand MD trajectory. Two backends: a fast OpenMM GBn2 path (no extra dependencies) and an AmberTools MMPBSA.py path that supports both GB (multiple igb models) and Poisson-Boltzmann PB on the same... |
| [drug-molecular-fingerprints](drug-molecular-fingerprints/SKILL.md) | Compute Morgan/ECFP fingerprints, Tanimoto similarity, and optional Butina clusters/heatmaps for small-molecule comparison. |
| [drug-pocket-detection](drug-pocket-detection/SKILL.md) | Identify and rank ligandable pockets on a protein structure or model using geometry (fpocket) or an ML predictor (P2Rank). Returns ranked pockets with lining residues, geometric center, volume, and a druggability score per pocket. Excludes docking; pair with drug-binding-site-definition or... |
| [drug-pose-validation](drug-pose-validation/SKILL.md) | Validate docked or generated ligand poses for physical plausibility using PoseBusters, filtering out chemically invalid or clashing poses before downstream refinement. |
| [drug-protein-ligand-md](drug-protein-ligand-md/SKILL.md) | Run a protein-ligand MD simulation in OpenMM with energy minimization, restrained equilibration, and production NPT, producing trajectory and checkpoint files for downstream analysis. |
| [drug-protein-prep](drug-protein-prep/SKILL.md) | Prepare macromolecular receptor structures (PDB/mmCIF or RCSB PDB ID) for docking or simulation by fixing common structure issues and adding hydrogens. |
| [drug-redocking-rmsd](drug-redocking-rmsd/SKILL.md) | Compute symmetry-corrected heavy-atom RMSD between docked poses and a reference crystal ligand to validate docking protocols. |
| [drug-retrosynthesis](drug-retrosynthesis/SKILL.md) | Predict synthetic accessibility and retrosynthetic pathways for novel molecules using the IBM RXN API. |
| [drug-trajectory-analysis](drug-trajectory-analysis/SKILL.md) | Analyze a protein-ligand MD trajectory to compute ligand RMSD, pocket RMSF, hydrogen bonds, contact occupancy, and protein-ligand interaction fingerprints over time. |
| [general-arxiv-search](general-arxiv-search/SKILL.md) | Search and retrieve research papers from ArXiv API for scientific research. |
| [general-biorxiv-search](general-biorxiv-search/SKILL.md) | Search and retrieve preprint metadata from bioRxiv and medRxiv APIs for biological and medical research. |
| [general-deep-research](general-deep-research/SKILL.md) | Perform iterative, deep, and comprehensive literature research on a specific materials/chemistry topic. |
| [general-patent-search](general-patent-search/SKILL.md) | Search for patents by keyword, material name, or assignee using free data sources (Google Patents). |
| [general-plot-digitizer](general-plot-digitizer/SKILL.md) | Extract continuous X-Y data from experimental spectrum images (Raman, XRD, UV-Vis, IR, etc.) via hybrid VLM + CV pipeline and agent-in-the-loop workflow. |
| [general-presentation](general-presentation/SKILL.md) | Generate and iteratively refine PowerPoint presentations from simulation results using python-pptx. |
| [general-publisher-access-guard](general-publisher-access-guard/SKILL.md) | Avoid bot-blocking publisher websites by routing paper retrieval through legal open-access APIs and mirrors. |
| [mat-amorphization](mat-amorphization/SKILL.md) | Generate amorphorized structures from crystalline starting points using a melt-quench MD protocol. |
| [mat-calphad-phase-diagram](mat-calphad-phase-diagram/SKILL.md) | Calculate and plot multi-component temperature-composition phase diagrams from Thermodynamic Database (.tdb) files using CALPHAD methods. |
| [mat-calphad-property-diagram](mat-calphad-property-diagram/SKILL.md) | Calculate temperature-dependent thermodynamic properties like Equilibrium Phase Fractions for a specific alloy composition using CALPHAD models. |
| [mat-db-mp](mat-db-mp/SKILL.md) | Query Materials Project database for crystal structures, computed properties, elastic/magnetic data, and structurally similar materials using the MP API. |
| [mat-db-optimade](mat-db-optimade/SKILL.md) | Query the Crystallography Open Database (COD) and other OPTIMADE-compliant databases for experimental crystal structures. |
| [mat-defect-energy-dft](mat-defect-energy-dft/SKILL.md) | Calculate charged defect formation energies and transition level diagrams using pymatgen-analysis-defects and atomate2 VASP workflows. |
| [mat-defect-energy](mat-defect-energy/SKILL.md) | Calculate point-defect formation energies (vacancies, substitutions, interstitials) using MLIPs. |
| [mat-dft-electron-phonon](mat-dft-electron-phonon/SKILL.md) | Computes electron-phonon coupling to calculate temperature-dependent bandgap renormalization using atomate2. |
| [mat-dft-electronic-transport](mat-dft-electronic-transport/SKILL.md) | Compute electronic transport properties (mobility, conductivity, Seebeck coefficient) using DFT and AMSET via atomate2. |
| [mat-dft-ferroelectric](mat-dft-ferroelectric/SKILL.md) | Calculate the spontaneous ferroelectric polarization across a non-polar to polar structure transition using the Berry Phase method. |
| [mat-dft-lobster](mat-dft-lobster/SKILL.md) | Construct computational flows for VASP electronic structure projection via LOBSTER to calculate chemical bonding insights (COHP, atomic charges, DOS). |
| [mat-dft-mixing-functionals](mat-dft-mixing-functionals/SKILL.md) | Energy corrections needed when using certain MLIPs for phase diagram construction / formation energy calculations. |
| [mat-dft-vasp](mat-dft-vasp/SKILL.md) | Prepare VASP input files, run DFT calculations (locally or remotely via atomate2), and parse VASP output results. |
| [mat-dielectric-response](mat-dielectric-response/SKILL.md) | Calculate frequency-dependent dielectric response using atomate2 OpticsMaker and VASP. |
| [mat-diffusion-analysis](mat-diffusion-analysis/SKILL.md) | Calculate ionic diffusion coefficients and activation energy from MD trajectories using pymatgen. |
| [mat-disorder](mat-disorder/SKILL.md) | Generate ordered structures from disordered starting points with partial occupancies. |
| [mat-edi-mobility](mat-edi-mobility/SKILL.md) | Compute defect-limited carrier mobility and electron-defect scattering matrix elements in 2D and 3D semiconductors from first principles with Quantum ESPRESSO and the EDI plugin. |
| [mat-elasticity](mat-elasticity/SKILL.md) | Calculate the full elastic tensor and mechanical properties (bulk modulus, shear modulus, Young's modulus, Poisson's ratio) using MLIPs. |
| [mat-electrochemical-window](mat-electrochemical-window/SKILL.md) | Calculate the intrinsic electrochemical stability window (ECW) of a material using standard phase diagram thermodynamic methods. |
| [mat-electronic-structure](mat-electronic-structure/SKILL.md) | Calculate electronic band structure and density of states using atomate2 and VASP. |
| [mat-elemental-energies](mat-elemental-energies/SKILL.md) | A library of ground-state element structures and their energies calculated from MLIPs. Used to calculate formation energies of compounds. |
| [mat-epw-mobility](mat-epw-mobility/SKILL.md) | Compute phonon-limited carrier mobility and mode-resolved electron-phonon coupling in 2D materials from first principles with Quantum ESPRESSO and EPW. |
| [mat-equation-of-state](mat-equation-of-state/SKILL.md) | Calculate equation of state (bulk modulus, equilibrium volume) using MLIPs. |
| [mat-grain-boundary](mat-grain-boundary/SKILL.md) | Calculate grain boundary energies for tilt/twist grain boundaries (Σ-CSL boundaries) using MLIPs; output γ_GB vs. misorientation angle curves and identify low-energy special boundaries. |
| [mat-grand-canonical-mc](mat-grand-canonical-mc/SKILL.md) | Run Grand Canonical Monte Carlo (GCMC) simulations with cluster expansion models to map composition-temperature phase diagrams via chemical potential sweeps. |
| [mat-intercalation-voltage](mat-intercalation-voltage/SKILL.md) | Calculate the average intercalation voltage of cathode materials using MLIPs. |
| [mat-ionic-substitution](mat-ionic-substitution/SKILL.md) | Discover new crystal structures by data-mined ionic substitution — propose candidates from existing structures (forward) or find potential structures for a target composition (reverse). |
| [mat-kinetic-monte-carlo](mat-kinetic-monte-carlo/SKILL.md) | Simulate long-time kinetics using rejection-free kinetic Monte Carlo (KMC) with event catalog construction, rate assignment via TST/Arrhenius, detailed-balance validation, superbasin handling, and transport analysis. |
| [mat-lammps-md](mat-lammps-md/SKILL.md) | Build and run LAMMPS molecular dynamics with isolated MLIP-specific binaries (MACE, MatGL/CHGNet, FairChem) to avoid Python and Torch stack conflicts. |
| [mat-lattice-thermal-conductivity](mat-lattice-thermal-conductivity/SKILL.md) | Calculate lattice thermal conductivity of materials with MLIPs. |
| [mat-magnetic-density](mat-magnetic-density/SKILL.md) | Calculate magnetic moments and spin density from spin-polarized DFT calculations using VASP. |
| [mat-md-monitors](mat-md-monitors/SKILL.md) | Real-time monitoring tools for stability, equilibration, and diffusion during ASE molecular dynamics simulations. |
| [mat-md-probability-density](mat-md-probability-density/SKILL.md) | Calculate and visualize the probability density of diffusing ions from a Molecular Dynamics (MD) trajectory. |
| [mat-melting-point](mat-melting-point/SKILL.md) | Calculate the melting temperature of a material using the solid-liquid interface (coexistence) method. |
| [mat-phase-diagram](mat-phase-diagram/SKILL.md) | Retrieve and visualize pre-computed phase diagrams from Materials Project for thermodynamic stability analysis. |
| [mat-phase-field-conservative](mat-phase-field-conservative/SKILL.md) | Simulate conservative phase-fields (spinodal decomposition and phase separation) using the Cahn-Hilliard equation. |
| [mat-phase-field-non-conservative](mat-phase-field-non-conservative/SKILL.md) | Simulate non-conservative phase-fields (grain growth and phase transformations) using the Allen-Cahn equation. |
| [mat-phonon](mat-phonon/SKILL.md) | Calculate vibrational properties (phonon dispersions, density of states, thermal properties) using MLIPs. |
| [mat-pourbaix-diagram](mat-pourbaix-diagram/SKILL.md) | Calculate Pourbaix (pH-voltage) diagrams for aqueous electrochemical stability using water-corrected MLIP energies and pymatgen. |
| [mat-qha-thermal-expansion](mat-qha-thermal-expansion/SKILL.md) | Calculate Quasi-Harmonic Approximation (QHA) thermal properties using MLIPs. |
| [mat-random-structure-search](mat-random-structure-search/SKILL.md) | Generate random crystal structures for a given composition (AIRSS-style) and relax with MLIPs to find low-energy candidates. |
| [mat-reaction-network](mat-reaction-network/SKILL.md) | Predict thermodynamically optimal solid-state inorganic synthesis pathways and tabulates basic reactions. |
| [mat-sample-pes-by-md](mat-sample-pes-by-md/SKILL.md) | Sample off-equilibrium potential energy surface (PES), used for benchmarking and fine-tuning MLIPs. |
| [mat-solid-free-energy](mat-solid-free-energy/SKILL.md) | Calculate absolute solid Helmholtz free energy, and optional Gibbs free energy, with Frenkel-Ladd switching using portable MLIP wrappers on a pre-equilibrated periodic structure. |
| [mat-stability](mat-stability/SKILL.md) | Calculate the thermodynamic stability and energy above the convex hull (E_hull) of a material at 0K. |
| [mat-structure-novelty](mat-structure-novelty/SKILL.md) | Determine if a given structure matches known experimental or theoretical structures, or compare two user-provided structures. |
| [mat-surface-adsorption](mat-surface-adsorption/SKILL.md) | Calculate surface adsorption energies for adsorbate-surface combinations using MLIPs. |
| [mat-surface-energy](mat-surface-energy/SKILL.md) | Calculate surface energy of various (hkl) planes and generate the equilibrium crystal shape (Wulff shape). |
| [mat-synthesis-extraction](mat-synthesis-extraction/SKILL.md) | Extract structured synthesis procedures from a folder of PDFs using the LeMat-Synth GeneralSynthesisOntology schema, producing one JSON file per paper with per-material synthesis records. |
| [mat-synthesis-recommendation](mat-synthesis-recommendation/SKILL.md) | Query and rank synthesis recipes from Materials Project's text-mined literature database with precursors, procedures, and journal references. |
| [mat-wannier-tight-binding](mat-wannier-tight-binding/SKILL.md) | Construct and validate Wannier tight-binding models, inspect orbital localization and hopping amplitudes, and interpolate electronic bands from DFT or existing Wannier90 files. |
| [mat-xrd-calculator](mat-xrd-calculator/SKILL.md) | Calculate the X-ray Diffraction (XRD) spectrum of a material using pymatgen. |
| [mat-xrd-phase-analysis](mat-xrd-phase-analysis/SKILL.md) | Phase identification from experimental XRD using DARA's tree search (Ray-based). |
| [mat-xrd-refinement](mat-xrd-refinement/SKILL.md) | Perform Rietveld refinement from experimental XRD patterns using DARA (BGMN). |
| [ml-bayesian-optimization](ml-bayesian-optimization/SKILL.md) | Iteratively optimize expensive black-box objectives — such as materials properties, experimental yields, or simulation outputs — by learning from past evaluations to select the most promising next candidates. |
| [ml-cluster-expansion](ml-cluster-expansion/SKILL.md) | train a Cluster Expansion (CE) for lattice-based Monte Carlo simulation of disordered materials. |
| [ml-committee-uncertainty](ml-committee-uncertainty/SKILL.md) | Quantify prediction uncertainty of MACE MLIPs using committee (ensemble) models; flag high-uncertainty structures for DFT verification. |
| [ml-fairchem-finetune](ml-fairchem-finetune/SKILL.md) | Fine-tune Fairchem machine learning interatomic potentials (UMA, ESEN) on custom datasets. |
| [ml-foundation-potentials](ml-foundation-potentials/SKILL.md) | Guide for selecting the most appropriate foundation MLIP model based on simulation requirements. |
| [ml-generative-adit](ml-generative-adit/SKILL.md) | Generate novel crystal structures and molecules using ADiT (All-atom Diffusion Transformer), a unified latent diffusion model. |
| [ml-generative-diffcsp](ml-generative-diffcsp/SKILL.md) | Generate crystal structures with exact composition control using DiffCSP++ (space group + Wyckoff positions), or unconditionally from trained distributions. |
| [ml-generative-mattergen](ml-generative-mattergen/SKILL.md) | Generate inorganic material structures using MatterGen, a diffusion-based generative model. |
| [ml-mace-finetune](ml-mace-finetune/SKILL.md) | Fine-tune MACE machine learning interatomic potentials on custom datasets. |
| [ml-matgl-finetune](ml-matgl-finetune/SKILL.md) | Fine-tune MatGL machine learning interatomic potentials on custom datasets. |
| [ml-mlip-benchmark](ml-mlip-benchmark/SKILL.md) | Benchmark MLIP accuracy against a labeled dataset — compute MAE/RMSE for energy/atom and forces, and generate parity plots. |
| [ml-mlip-speed](ml-mlip-speed/SKILL.md) | Benchmark of inference speed of Machine Learning Interatomic Potentials (MLIPs). |
| [ml-property-predict-scd](ml-property-predict-scd/SKILL.md) | Train a model to predict custom properties of molecules or periodic materials using pretrained SelfConditionedDenoisingAtoms (SCD) foundation models. |
| [ml-property-predictor](ml-property-predictor/SKILL.md) | Train a property predictor head on top of a Machine Learning Interatomic Potential (MLIP) backbone (MACE or MatGL) to predict custom intensive or extensive properties from crystal or molecular structures. |
