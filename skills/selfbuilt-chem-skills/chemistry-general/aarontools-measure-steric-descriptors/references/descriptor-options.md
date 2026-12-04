# Conditional descriptor controls

## Sterimol options

**L convention.** Both CLIs accept Bondi or UMN radii; retain the chosen set throughout a comparison. For substituent Sterimol, `-l` requests the approximate original FORTRAN L convention. In 1.1 it replaces the root-radius offset with the ideal root-H bond length plus 0.40 angstrom; it does not return that offset alone. B parameters retain their definitions. Do not mix this L with the default L in one comparison.

```sh
substituentSterimol.py molecule.xyz -s 7 -a 1 -r bondi -l -o sterimol-old-L.tsv
```

**Cross-sections.** Use `-al` for widths at planes perpendicular to the axis. Positions are in angstroms measured from the origin of the selected L convention. First calculate whole-fragment L, then choose scientifically relevant interior positions. Example replaceable positions:

```sh
substituentSterimol.py molecule.xyz -s 7 -a 1 -r bondi -al "2.0,3.0" -o sterimol-slices.tsv
```

Rows follow the supplied position order; the L column records the effective slice position. Only atomic van der Waals spheres intersecting each plane contribute, with their intersection-circle radii. These widths are not whole-fragment descriptors. If requested L exceeds the computed maximum, 1.1 clamps it to that maximum; check the returned L against the request. An empty slice, or a tangent slice close to the endpoint, can produce zero B values and a warning. Do not silently treat a clamped or empty slice as the requested interior measurement.

**Vectors.** `-v` replaces the numeric table with Chimera/ChimeraX BILD arrows. Save separately:

```sh
substituentSterimol.py molecule.xyz -s 7 -a 1 -r bondi -v -o sterimol-vectors.bild
```

Use this to inspect the axis and extents alongside the same coordinates in an existing compatible viewer; it is not a replacement for the numeric table.

## Buried-volume controls

**Radius scan.** `-dr dR NUMBER` computes NUMBER radii beginning with `-r`, increasing by dR each time. Supply a positive integer NUMBER and radii greater than zero. For example, this requests 3.0, 3.25, 3.5, 3.75 and 4.0 angstroms:

```sh
percentVolumeBuried.py complex.xyz -c 1 -r 3.0 -dr 0.25 5 -v bondi -s 1.17 -m Lebedev -o buried-scan.txt
```

Every row uses its own sphere volume as denominator. A percentage need not increase with radius; compare structures at matching radii, atom policies and numerical settings.

**Resolution.** Lebedev defaults are `-rp 20 -ap 1454`. Allowed radial counts are 20, 32, 64, 75, 99, 127; angular counts are 110, 194, 302, 590, 974, 1454, 2030, 2702, 5810. If a small difference matters, repeat the same inputs and selections at denser settings, for example `-rp 64 -ap 5810`, writing a fresh file. Assess stability at the precision required by the scientific question; no universal convergence threshold is prescribed here.
