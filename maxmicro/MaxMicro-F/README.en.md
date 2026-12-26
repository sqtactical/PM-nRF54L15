[← MaxMicro](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# MaxMicro rev F: bare nRF54LM20A

![Both sides of the board](docs/caras.png)

> [!IMPORTANT]
> **Version 2.1.** RAW is the battery, wired to B+, as on the original Pro Micro. If you need a 5 V output there, build the [`-5V` version](../MaxMicro-F-5V/README.en.md). On v1.0 boards (no number on the silkscreen) **never connect a battery to RAW**: [why](../../VERSIONS.en.md).

This is [rev F](../../rev-F/F/README.en.md) with a **switching charger of up to 2 A** on the bottom side. Same size and same 24 pins.

- **Charging**: 0.5 A by default, 1 A or 2 A by closing a jumper.
- **Firmware**: [the same as rev F](../../firmware/README.en.md#nrf54lm20a-rev-e-and-f), which builds but is untested.
- **Parts**: 56, assembled **on both sides**. The bottom is no longer flat: parts stick out 1 to 1.5 mm.
- **Status**: passes ERC and DRC with no errors. **Not built or tested.**

> [!CAUTION]
> The Bluetooth radio is **not tuned**, and the switching charger adds noise nearby. Read the [RF warning](../../rev-F/F/README.en.md) before building it.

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
- **On battery without USB**, the board is powered through a diode, as in rev F.
- **RAW** is wired to B+: connect the battery to either one, never 5 V.
- **Noise**: the charger only switches while USB is connected. It sits at the USB end, away from the antenna, but its effect on the radio has not been measured.

The 2 A path was calculated on the actual board copper: under 10 mΩ per section and 0.7 A at most per via. These are calculations, not measurements.

## Pinout

![Pinout](docs/pinout.en.png)

Programming and the test pads are the same as in [rev F](../../rev-F/F/README.en.md).

## Manufacturing

Use `fabricacion/gerbers.zip`, `BOM.csv` and `CPL.csv`: 4 layers, 1.6 mm, 1 oz outer copper.

- Order assembly **on both sides**.
- Check the rotation of the charger, **U4**, in the preview. I could not compare it with the LCSC footprint.
- Also read the [checks before ordering](../../rev-D/D/README.en.md#check-before-ordering).

In EasyEDA Pro, open [`easyeda/PM-nRF54-MaxMicro-F.epro2`](easyeda/PM-nRF54-MaxMicro-F.epro2), the native project ([what to keep in mind](../../rev-D/D/README.en.md#easyeda)). You can also import `easyeda/importar-en-easyeda.zip`. If you downloaded it before 26/12/2026 at 19:00, get it again: the J5 antenna connector was 0.47 mm out of place. The gerbers were always right.

## Regenerate

Run `tools\build_sch.ps1` and then `tools\check.ps1`. The charger block is in `tools/design.py`: `POURS`, `CHGV` and `FIXB`.
