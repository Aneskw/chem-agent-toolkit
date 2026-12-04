# Display and output controls

Use these controls when the full spectrum is crowded or several calculation files need exporting.

## Ranges and layout

A single range crops the x-axis; comma-separated ranges create interrupted sections. Limits, centers, and widths are in cm^-1.

```sh
plotIR.py frequency.log -t absorbance -na -r 800-1800 -o fingerprint.png
plotIR.py frequency.log -t absorbance -na -r 800-1800,2800-3300 -fw 8 -fh 4 -rx -o sections.png
```

Alternatively supply matching lists of section centers and positive widths together:

```sh
plotIR.py frequency.log -t absorbance -na -sc 1300,3050 -sw 1000,500 -o sections.png
```

Use either `-r` or the `-sc`/`-sw` pair. The script rejects an incomplete pair or mixing both styles. Sections are sorted by center, descending under the default reversed axis. Figure width (`-fw`) and height (`-fh`) are in inches; `-rx` rotates x tick labels 45 degrees. These controls change display, not the computed normalization: a cropped peak need not reach unit amplitude.

## Multiple calculation files

The command clears the figure for each calculation. A fixed `-o spectrum.png` is reused and can overwrite earlier figures. Either invoke separately with distinct destinations, or use literal filename placeholders:

```sh
plotIR.py sample-a.log sample-b.log -t absorbance -na -p pseudo-voigt -fwhm 15 -o '$INFILE-ir.png'
```

This writes `sample-a-ir.png` and `sample-b-ir.png` in the current directory. `$INFILE` is the input basename without its final extension; `$INDIR` is the input directory. Single quotes preserve these literals in PowerShell and POSIX shells; in Windows cmd use double quotes instead.

Equal basenames from different directories still collide in the current directory. Keep each output next to its input using `-o '$INDIR/$INFILE-ir.png'` for inputs supplied with nonempty directory components, or assign distinct outputs in separate calls. The placeholder command does not create directories or perform collision detection. These are separate spectra, with separate normalizations, not an ensemble result.