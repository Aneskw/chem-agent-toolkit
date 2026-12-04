# Ru/Cp* coordination-isomer mode

Use this branch when the supplied structures and analysis request follow the allene/Ru coordination-isomer model. The original [supporting information](https://acs.figshare.com/doi/suppl/10.1021/jacs.3c11448), pp. S46–S48 and Figure S1, uses optimized geometries exported from Gaussian log files to XYZ. Supply that preparation externally; this package starts from those XYZ files.

Apply the common web workflow with:

| Selection or setting | Study model |
|---|---|
| Sphere-center atom | Ru |
| Center distance | 0.0 Å |
| z-axis point | Geometric center of the five Cp* ring carbons |
| Counted fragment | Complex after excluding Ru and the Cp* fragment |
| Radii | Bondi radii scaled by 1.17 |
| Sphere radius | 3.5 Å |
| Mesh | 0.10 Å |
| H atoms | Omitted |

Select Ru and the ring atoms for frame construction before deleting Ru and the complete excluded Cp* fragment, including its methyl substituents. Record the actual atom lists for each supplied geometry. The remaining atoms define the occupancy being compared; this is not the occupancy of the entire intact complex.

The SI describes the xz selection only as the Cp* ring plane and gives no atom indices or z sign. Because the interface averages selected atoms, selecting the same five ring carbons for z and xz would leave the azimuth undefined. For a new comparison, use a declared corresponding off-axis ring atom as the xz anchor, record the z sign, and verify the frame in Preview. This supplies an explicit new convention; it does not recover the historical map orientation. If exact historical quadrants/maps are required, obtain the original atom-indexed selections rather than guessing them.

The study used SambVca 2.0. This package uses the current official 2.1 web interface. The official release notes dated 2019-07-20 document changed sphere integration and molecular orientation algorithms. Thus 2.1 calculations with these settings are a current implementation of the descriptor workflow; exact equality to historical 2.0 percentages or maps is not established. Run all members of a new comparison in 2.1 rather than mixing historical values with new values.
