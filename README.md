# VoidCloud case

Holds a first-gen WD My Cloud board still screwed to its 3.5" hard drive.
Outside size: 168 x 130 x 53 mm with the flat lid (screw heads sit sunk in), about 79 mm tall with the fan lid.

Not test-printed yet. Print the template and a port plate first.

## Print
All parts sit flat as exported. PETG, 0.2 mm layers, 3 walls, 15% infill, no supports.

| File | Print it? |
|---|---|
| `fit_template.stl` | First: its 3 larger holes should line up with the board's screw holes |
| `port_plate_7mm.stl` | One: made for the measured 7 mm spacers (no dots). The 4, 6 and 8 mm ones (1, 2, 3 dots) are spares |
| `body.stl` | Yes |
| `lid_flat.stl` or `lid_fan_80mm.stl` | One. The fan lid takes an 80 x 80 x 25 mm fan |

## Hardware
- 3 x 6-32 x 1/4" hard drive screws (sides of the drive)
- 4 x M3 x 12 screws for the lid (they cut their own thread)
- 4 stick-on rubber feet, about 5 mm tall, so air reaches the floor vents
- Fan lid: 80 mm fan and its screws, with its own power (for example a USB fan)

## Assemble
1. Leave the board screwed to the drive with its spacers. Remove the rubber bumper studs from the drive's sides.
2. Lower it in, board on top, ports facing the open slot.
3. Fit the drive screws: two through the back wall, one through the deep hole in the port side.
4. Slide the port plate down into its groove, then screw on the lid.

## Change it
Edit the sizes at the top of `case.py` (`GAP` is the spacer height), then run it from this folder.
It needs Python with: numpy trimesh shapely scipy matplotlib manifold3d networkx

## Licence
[MIT](LICENSE).
