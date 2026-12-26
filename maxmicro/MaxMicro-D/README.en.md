[← MaxMicro](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# MaxMicro rev D: nRF54L15 and CH32V203

![Both sides of the board](docs/caras.png)

> [!IMPORTANT]
> **Version 2.1.** RAW is the battery, wired to B+, as on the original Pro Micro. If you need a 5 V output there, build the [`-5V` version](../MaxMicro-D-5V/README.en.md). On v1.0 boards (no number on the silkscreen) **never connect a battery to RAW**: [why](../../VERSIONS.en.md).

This is [rev D](../../rev-D/D/README.en.md) with a **switching charger of up to 2 A** on the bottom side. Same size and same 24 pins.

- **Charging**: 0.5 A by default, 1 A or 2 A by closing a jumper.
- **Firmware**: the same as rev D, because no pin changes.
- **Parts**: 41, assembled **on both sides**. The bottom is no longer flat: parts stick out 1 to 1.5 mm.
- **Status**: passes ERC and DRC with no errors. **Not built or tested.**

## Choosing the current

The jumpers are on the bottom side. Close them with a blob of solder.

| Current | Jumper | Minimum battery | USB charger |
|---|---|---|---|
| **0.5 A** (default) | None | 500 mAh | 5 V, 1 A |
| **1 A** | `1A` | 1000 mAh | 5 V, 2 A |
| **2 A** | `2A` | 2000 mAh | 5 V, 3 A |

If you close both, 2 A wins. Always check the charging current your battery accepts.

> [!WARNING]
> - The board **does not measure battery temperature**. Do not charge at 0 °C or below, or leave it charging at 2 A unattended.
> - **There is no reverse polarity protection.** Use a protected single-cell LiPo.
> - The board gets warm at 2 A: about 1 W is lost. Do not put it in an unventilated case.

## How it works

- **Charger**: ETA6003, switching at 3 MHz, up to 4.2 V. If the USB port cannot supply enough, it lowers the current by itself.
- **Red LED**: shows the charging status.
- **On battery without USB**, the board is powered through a diode, as in rev D.
- **RAW** is wired to B+: connect the battery to either one, never 5 V.
- **Noise**: the charger only switches while USB is connected. It sits at the USB end, away from the antenna, but its effect on the radio has not been measured.

The 2 A path was calculated on the actual board copper: under 10 mΩ per section and 0.7 A at most per via. These are calculations, not measurements.

## The USB oscillator

The CH32V203's internal clock does not meet the accuracy USB requires. This board has an 8 MHz oscillator (Y1) on the bottom side, powered only while USB is connected.

The official DAPLink does not use it. To take advantage of it, flash the CH32 with [`DAPLink-MaxMicro-D-Y1.bin`](firmware/DAPLink-MaxMicro-D-Y1.bin) instead of `DAPLink.bin`; the rest of the process is [the same as on rev D](../../rev-D/D/README.en.md#programming). If Y1 does not start, the firmware uses the internal clock, like the official one.

**It has only been tested in a simulator**, not on a board. If it fails, flash the official one. How it is made: [firmware](firmware/README.en.md).

## Pinout

![Pinout](docs/pinout.en.png)

Programming and the test pads are the same as in [rev D](../../rev-D/D/README.en.md).

## Manufacturing

Use `fabricacion/gerbers.zip`, `BOM.csv` and `CPL.csv`: 4 layers, 1.6 mm, 1 oz outer copper.

- Order assembly **on both sides**.
- Check the rotation of the charger, **U4**, in the preview. I could not compare it with the LCSC footprint.
- Also read the [checks before ordering](../../rev-D/D/README.en.md#check-before-ordering).

In EasyEDA Pro, open [`easyeda/PM-nRF54-MaxMicro-D.epro2`](easyeda/PM-nRF54-MaxMicro-D.epro2), the native project ([what to keep in mind](../../rev-D/D/README.en.md#easyeda)). You can also import `easyeda/importar-en-easyeda.zip`.

Check the rotation and pins of **Y1** against its datasheet: 1 and 4 to 3.3 V, 2 to ground, 3 output.

## Regenerate

Run `tools\build_sch.ps1` and then `tools\check.ps1`. The charger block is in `tools/design.py`: `POURS`, `CHGV` and `FIXB`.
