# USF Boccia CARTT: ball test rig

A test rig that measures how straight a boccia ball rolls and estimates how far its center of mass sits from its geometric center. It is being designed for Paralympic athletes who play with a ramp.

**Status:** concept for review, December 2026. Nothing here has been built or tested. Ramp dimensions are estimated from video, and friction values are assumed.

![Rig layout](docs/images/layout.png)

## Open in a browser

- [3D rig layout](https://buttonoperator.github.io/USFbocciaCARTT/layout.html): interactive model and rolling simulation
- [Wiring diagram](https://buttonoperator.github.io/USFbocciaCARTT/wiring.html): pin table, receiver circuit, and power-up steps
- [Bill of materials](hardware/bill-of-materials.csv): parts table. The [editable spreadsheet](https://claude.ai/artifact/AjQ4fZdN9XAV29LovhkqCY) opens only for people it is shared with

## Contents

| File | Purpose |
| --- | --- |
| [docs/layout.html](docs/layout.html) | Interactive 3D layout, rolling simulation, and dimensioned top and side drawings |
| [docs/wiring.html](docs/wiring.html) | Wiring diagram, lane receiver circuit, pin table, cable list, and first power-up steps |
| [hardware/bill-of-materials.csv](hardware/bill-of-materials.csv) | Parts, quantities, prices, and sources |
| [tools/make_wiring.py](tools/make_wiring.py) | Generates `docs/wiring.html`. Edit this script, not the generated page |

GitHub shows `.html` files as code, so use the browser links above. To work offline, download the repository and open the files directly; the 3D view still needs an internet connection.

## Sensors

| Part | Job |
| --- | --- |
| Start beam | Records the moment of release |
| Exit speed gate, beams at 50 and 150 mm | Measures initial speed |
| Lane lasers, 55 mm each side of center | Detect which side the ball strays to, and when |
| Sliding end beam, 600 to 1,900 mm | Adds the timing point that converts a lane break into a distance |
| Overhead camera, 240 fps | Tracks the full path, used to estimate the center of mass offset |
| Balance tray, three load cells | Measures the balance point directly, to check the rolling result |

## Test method

1. Roll the ball with its marked side to the right, then again with it to the left.
2. Half the difference in sideways drift is caused by the ball. The average is caused by ramp aim and floor tilt.
3. Repeat on three perpendicular axes, five rolls in each direction: 30 rolls per ball.

Slow rolls show imbalance most clearly. Rolls at match speed show how much it matters in play.

## Wiring

![Wiring diagram](docs/images/wiring.png)

## Cost

Estimated total: **$1,040.96** before tax and shipping, or $690.08 without the Taraflex surface, which needs a quote. Only about 20% of the total comes from listed store prices; the rest are estimates. Prices were checked on 2026-12-18.

## Measure or confirm before ordering

- [ ] Ramp height, channel width, rail height, foot radius, and lip height above the floor
- [ ] Release height the athletes use for a 5 m target
- [ ] Skid length after the ball leaves the ramp, from slow-motion video. This decides whether a 2 m pad is long enough
- [ ] Laser class on the datasheet. It must be Class 2
- [ ] Taraflex type and price for a 2 m x 1 m piece
- [ ] Circuit review by lab staff

## Competition use

The rig is for training and testing only. Confirm the current World Boccia rules before using any ramp attachment or marking balls for competition.
