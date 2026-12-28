# P3A stereo v1.0

A stereo discrete class AB power amplifier based on Rod Elliott's [ESP Project 3A](https://sound-au.com/project3a.htm), with [ESP Project 33](https://sound-au.com/project33.htm)-style speaker protection, on a single 2-layer PCB designed in KiCad 10.

## Specs

| | |
|---|---|
| Topology | LTP input, VAS with bootstrap, CFP (Sziklai) output stage |
| Supply | ±24 V from 2 × Mean Well LRS-150-24 in series |
| Output | about 25 W per channel into 8 Ω |
| Gain | about 23 (27 dB) |
| Output transistors | TIP35C / TIP36C, off-board on heatsinks |
| Protection | DC detection + turn-on delay, relay per channel (Finder 40.31) |
| PCB | 103 × 144.5 mm, 2-layer |

## Repo contents

- `amp.kicad_sch`, `speaker_protection.kicad_sch`: schematics
- `amp.kicad_pcb`: PCB layout
- `amp.csv`: BOM

## Setup

1. Set the bias trimmers (RV2/RV3) to maximum resistance, which gives minimum bias.
2. For the first power-up, put 47 Ω resistors in series with each rail and fit the fuses for one channel only.
3. Measure across the 0.33 Ω emitter resistor (R27 left, R29 right) and turn the trimmer down slowly until you read about 10–15 mV.
4. Check the output DC offset. The prototype measured about ±6 mV.
5. Remove the series resistors, fit all fuses, and check that the relays click in after a few seconds.

## Known issues (v1.0)

- **RV1 (volume) is wired in reverse:** the source is on pin 1 and GND on pin 3, so clockwise turns the volume down and the log taper is inverted. This will be fixed in v1.1.
- **Q22:** use a **BC556** instead of the BC327. The stacked relay flyback clamps can exceed the BC327's 45 V V<sub>CEO</sub>.
- **Fuse clips:** the footprint fits the Littelfuse **01110005MR** (inline legs), not the 01110501Z; in the current design they are very close together and risk shorting. I got around that by covering them with Kapton tape. Will be fixed in v1.1.
- **Driver/bias thermal bar:** the TO-126 backs are live (collector). Insulate the aluminium bar with Kapton or mica.
- Some details of the schematic no longer reflect the final spec (will update the schematic soon).
- **Footprint placements:** placement of some components makes for hard access to connections. Will be fixed in v1.1.
- **"Difficult" footprints:** the TO-92 transistors use a footprint with straight terminals, making the holes very close together and harder to solder. Ideally v1.1 will use a more solder friendly footprint.


## To do:

- [ ] 3D model for an enclosure (in progress)
- [ ] Address the [known issues](#known-issues-v10)


## Safety

This project involves mains voltage. Earth the SMPS cases, insulate every mains connection, and never work on it while it's plugged in.

## Credits

The circuit is based on designs by Rod Elliott, [Elliott Sound Products](https://sound-au.com). The PCB layout and modifications are my own.
