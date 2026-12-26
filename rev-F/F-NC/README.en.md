[← Rev F](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# Pro Micro nRF54LM20A bare chip, without charger (rev F-NC)

![Both sides of the board](docs/caras.png)

> [!IMPORTANT]
> **Version 2.0.** RAW is the battery, wired to B+, as on the original Pro Micro. If you need a 5 V output there, build the [`-5V` version](../F-NC-5V/README.en.md). On v1.0 boards (no number on the silkscreen) **never connect a battery to RAW**: [why](../../VERSIONS.en.md).

This is the [bare-chip board](../F/README.en.md) **without the battery charger**, for nodes powered over USB, or whose battery is charged elsewhere. It has 42 parts to assemble instead of 48.

- **Same as the original**: pins, chip, RF, antenna and USB. Both will share the same firmware.
- **Removed**: the MCP73831 charger (U4), its resistors (R5, R10), the charge LED (LED2, R7), C4 and the `470mA` jumper (JP1).
- **Status**: passes ERC and DRC with no errors. **Not built or tested.**

> [!CAUTION]
> The Bluetooth radio is **not tuned**. Read the [RF warning](../F/README.en.md) before building it.

## Power

- **USB**: 5 V from the USB-C connector.
- **RAW**: wired to B+, it is the battery.
- **Battery**: B+ and B- are still there and power the board through a diode, but **USB does not charge it**. Use a protected single-cell LiPo and charge it separately.

> [!WARNING]
> The board has no reverse polarity protection and no low-battery cut-off.

## Files

- `fabricacion/`: gerbers, BOM, CPL and schematic PDF.
- [`easyeda/PM-nRF54-F-NC.epro2`](easyeda/PM-nRF54-F-NC.epro2): native EasyEDA Pro project.
- `easyeda/importar-en-easyeda.zip`: for EasyEDA Pro. If you downloaded it before 26/12/2026 at 19:00, get it again: the J5 antenna connector was 0.47 mm out of place. The gerbers were always right.
- `hardware/`: KiCad 10 project.

The pinout, programming steps and [checks before ordering](../../rev-D/D/README.en.md#check-before-ordering) are those of the [original board](../F/README.en.md).

## Regenerate

Run `tools\build_sch.ps1` and then `tools\check.ps1`. The tracks in `tools/route_out.json` are the original ones, minus those that went to the charger (`tools/podar.py`).
