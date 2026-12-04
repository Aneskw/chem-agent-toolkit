# Configure an AARON cluster installation

Read this when the required Perl/Gaussian/scheduler installation is not already configured. Setup is site-specific; obtain Gaussian and HPC access through the institution's existing licensed installation.

Official guides:

- [Getting Started with AARON](https://github.com/QChASM/Aaron/wiki/Getting-Started-with-AARON)
- [Full Perl AaronTools setup](https://github.com/QChASM/AaronTools/wiki/Setting-up-AaronTools)

## Obtain the pinned sources

Use a Bash-compatible cluster shell. Choose an installation parent directory, here represented by `/path/to/QChASM`, and retain the required repository directory names:

```bash
export QCHASM=/path/to/QChASM
cd "$QCHASM"
git clone https://github.com/QChASM/AaronTools.git AaronTools
git -C AaronTools checkout ed5024e1707ac85127388de4469092024571710a
git clone https://github.com/QChASM/Aaron.git Aaron
git -C Aaron checkout 3d160de795f1704302c74667efc41920b4ec3f87
export PATH="$QCHASM/Aaron/bin:$QCHASM/AaronTools/bin:$PATH"
```

Create the chosen parent beforehand if it does not exist. The Python AaronTools package does not supply this driver's Perl modules.

Perl must be able to load Math::Vector::Real and Math::MatrixReal, obtained through CPAN or the site's supported Perl environment. The official guide uses `PERL_LIB` for their installation directory. Set it to the actual module location, and persist the environment in the appropriate shell startup configuration.

Set `QUEUE_TYPE` to one of `PBS`, `Slurm`, `SGE`, or `LSF`, matching the available scheduler. Gaussian09 or Gaussian16 must already be runnable from compute jobs.

## Supply template.job

Create `$QCHASM/AaronTools/template.job` by adapting a known-working Gaussian submission script for this cluster. Retain the site's module initialization, queue/account settings, scratch handling, Gaussian executable, and output paths. Replace changing fields with the upstream placeholders:

| Placeholder | Meaning |
|---|---|
| `$jobname` | Calculation/job name used for input and output paths |
| `$walltime` | Wall time in hours |
| `$numprocs` | Processor count |
| `$memory` | Scheduler memory request |
| `$G09memory` | Memory available to Gaussian |

The template must arrange for Gaussian to receive the intended processors and memory, through the site's invocation flags or Default.Route configuration. This Perl workflow does not place those allocations in Gaussian input files for you.

Resource quantities can be derived in a `&formula&` block at the template's end. The official example is:

```text
&formula&
$memory=$numprocs*2
$G09memory=$numprocs*1.5
&formula&
```

These example values represent GB per processor and are not universal resource requirements. Keep units in the scheduler directives and Gaussian invocation consistent with the derived values; scheduler memory must cover the actual job. Use the official guide's template example as syntax guidance, not as a portable submission script.

## Supply .aaronrc defaults

Create `$QCHASM/Aaron/.aaronrc`. Put a `gen=` path first, even when no external basis definitions are used, followed by `Default` with no leading spaces. For example:

```text
gen=/path/to/basis-files/
Default
solvent=gas
temperature=298
low_method=PM6
method=B97D
basis=6-31G
denfit=1
charge=0
mult=1
wall=12
n_procs=8
short_wall=2
short_procs=2
```

Use real paths and site-appropriate allocations. `wall` and `short_wall` are hours; `n_procs` and `short_procs` are processor counts. Short settings apply to initial low-level work. Temperature is K. For a continuum-solvent computation, provide the intended `solvent` and `solvent_model`, for example PCM, in the input or defaults.

User overrides can reside in `$HOME/.aaronrc`; explicit run inputs override defaults. Inspect the effective parameters in the driver log before interpreting the calculations. A full installation also includes the upstream environment/job-submission checks described in the two guides; use those through the site's established setup process before launching a large screen.

Return to SKILL.md and create the run directory outside the installation and personal library trees.
