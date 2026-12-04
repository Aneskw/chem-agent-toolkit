# Prepare the three vertical electronic states with Gaussian

Read this only when suitable N, N+1 and N-1 wavefunctions are not already available. The output returns to the shared Multiwfn function 22 workflow.

## Gaussian environment

Use licensed **Gaussian 16 Rev. C.02** on a listed compatible platform for the Linux example below: AMD/Intel x86_64 with AVX2 and an OS listed in the [official platform matrix](https://gaussian.com/g16/g16_plat.pdf), such as Red Hat Enterprise Linux 8.3. GPU hardware is unnecessary for the CPU route. Do not assume the C.02 Linux binary is a Windows executable.

Obtain Gaussian through your institution's licensed installation or [Gaussian orders](https://gaussian.com/orders/). Follow the [UNIX binary installation instructions](https://gaussian.com/g16/g16bin_install.pdf); [official technical support](https://gaussian.com/techsupport/) provides platform-specific installers, maintenance and documentation. Have the installation owner configure group access and writable scratch space.

For an already installed UNIX binary, the supported Bash environment setup is:

```bash
export g16root=/opt/gaussian
export GAUSS_SCRDIR=/scratch/your-user/gaussian
. "$g16root/g16/bsd/g16.profile"
```

These are replaceable paths. g16root is the parent of the g16 directory; GAUSS_SCRDIR must already exist and be writable with adequate capacity. See [Running Gaussian](https://gaussian.com/running/).

## Generate inputs in the analysis directory

Start Multiwfn 2026.11.29 in the writable analysis directory, loading the optimized N-state structure, for example molecule.xyz. Enter main function 22, then option 1 to generate wavefunctions for N, N+1 and N-1 states.

At the prompts, supply the selected Gaussian single-point keywords and the charge/multiplicity for each state. Multiwfn generates N.gjf, N+1.gjf and N-1.gjf in the current directory using the loaded coordinates, with output requests for the corresponding .wfn files.

For the manual's **neutral closed-shell phenol illustration**, pressing Enter at the keyword prompt uses B3LYP/6-31G*, and pressing Enter at the state prompt uses:

| Electron state | Charge | Multiplicity |
| --- | --- | --- |
| N | 0 | 1 |
| N+1 | -1 | 2 |
| N-1 | +1 | 2 |

This is an interface example, not a default state assignment or mandatory model for other molecules. Replace it with the supplied appropriate model and states. For electron-addition calculations needing diffuse functions, choose an adequate basis consistently in all three jobs; the manual specifically notes the limitations of its compact demonstration basis for anions.

For a supplied mixed basis/ECP model, put its complete definitions in basis.txt in this directory before generation. When the input keywords contain gen or genecp, Multiwfn appends basis.txt to each generated job. Verify that the element blocks match the molecule; do not invent basis/ECP assignments.

Inspect the generated files together: same atom identities/order and coordinates, same method/basis/ECP and other calculation settings, intended state charges/multiplicities, single-point tasks, and distinct wavefunction destinations. Retain a copy of these inputs. Do not add Opt to the charged jobs.

## Run and return wavefunctions

Use manual execution to retain calculation logs. If preparing on Windows for a Linux Gaussian host, transfer the three generated inputs and any required input resources to one working directory on that host. In its configured Bash environment:

```bash
g16 < N.gjf > N.log
g16 < 'N+1.gjf' > 'N+1.log'
g16 < 'N-1.gjf' > 'N-1.log'
```

Inspect each log for successful calculation completion and SCF convergence before accepting its wavefunction; investigate failures or an inappropriate electronic state rather than treating a present file as proof of success.

With the generated relative wavefunction destinations unchanged, Linux Gaussian writes N.wfn, N+1.wfn and N-1.wfn in the job directory. Copy all three completed wavefunctions back to the original Multiwfn analysis directory, preserving their electron-state mapping, and retain the Gaussian inputs/logs. For manual runs using an existing licensed Windows Gaussian installation, the Multiwfn manual warns that these relative output names instead land in Gaussian's scratch directory: recover them there and copy them to the analysis directory before analysis.

An alternative is to set gaupath in Multiwfn's settings.ini to the Gaussian executable and accept Multiwfn's automatic execution prompt. That route returns the three .wfn files to the current directory but automatically deletes generated .gjf and .out files; preserve needed provenance before choosing it.

Return to function 22, option 2 for the Hirshfeld-condensed table and/or option 3 for real-space grids. Never combine a newly generated state with an older state from a different geometry or model.