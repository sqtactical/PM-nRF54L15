[← Rev D](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# PM-nRF54L15 · low-cost D (rev D-ECO)

![Both sides of the board](docs/caras.png)

[Rev D](../D/README.en.md) adapted to **JLCPCB's economic assembly**: 4 layers, parts on one side and almost all of them basic. **The nRF module does not come fitted: you solder it.**

- **Pinout and firmware**: the same as [D](../D/README.en.md), including how to flash it. RAW is the battery, wired to B+.
- **Status**: designed and checked with ERC/DRC. **Not built or tested.**

## What changes from D

| | D | D-ECO |
|---|---|---|
| JLCPCB assembly | Standard | Economic, 2 to 50 boards |
| nRF module | Fitted by JLCPCB | **You solder it** |
| USB-C | Sunken | Sits on top: about 3.3 mm tall, sticks out 1.1 mm |
| Charger | MCP73831, 100 or 470 mA | TP4054, 100 or 400 mA |
| User / charge LED | Green / red, 0402 | White / red, 0603 |
| Non-basic parts | Almost all the chips | 5: CH32, TMUX1511, USB, USB protection and regulator |

**This one or the [C.2-ECO](../../rev-C.2/C.2-ECO/README.en.md)?** D-ECO uses a cheaper USB chip and an existing DAPLink firmware. C.2-ECO has 2 layers and one fewer non-basic part to pay for.

**Fixed assembly cost per order**: about $25, against about $64 for D. This is worked out from [JLCPCB's rates](https://jlcpcb.com/help/article/pcb-assembly-price) in December 2026, without parts, board or shipping. Their site gives the real price.

## Ordering it

1. Upload `fabricacion/gerbers.zip`: 4 layers, 1.6 mm. There is an [experimental 2-layer version](../D-ECO-2L/README.en.md), the D-ECO-2L: use the three files in its folder, without mixing them. [What you lose](../../VERSIONS.en.md#2-layer-versions).
2. Choose **Economic** assembly, top side, and upload `BOM.csv` and `CPL.csv`. Module U1 is left out of the list on purpose.
3. **Check the rotation of U2 to U7, Q1, D1, D2, J1, LED1 and LED2 in the preview.** We could not check it against JLCPCB's footprints.
4. Buy the E73-2G4M54LP(15) or E73-2G4M08S1FX module separately.

## Soldering the module

All 40 contacts are underneath, so an ordinary soldering iron does not reach them. You need hot air or a hot plate.

1. If the pads arrive without solder, apply a thin layer of paste. If they already have some, flux is enough.
2. Place the module with the antenna towards the edge opposite the USB, lined up with the white outline.
3. Heat it until it settles by itself. Do not press.
4. Before connecting anything, check that VCC and GND are not shorted.

## Power

- Single-cell LiPo battery on **B+** and **B-**. **No reverse polarity protection**: use batteries with protection.
- **Charges at 100 mA** by default. The `400mA` jumper (bottom side) raises it to about 400 mA, only for batteries of 400 mAh or more.
- RAW and B+ are the same point: connect the battery to one of them, never 5 V.

## Regenerating

Same as the others, from this folder: `tools\build_sch.ps1`, `tools\build_pcb.ps1 -NoRoute` and `tools\export.ps1`.

## EasyEDA

In EasyEDA Pro, open [`easyeda/PM-nRF54-D-ECO.epro2`](easyeda/PM-nRF54-D-ECO.epro2), the native project ([what to keep in mind](../D/README.en.md#easyeda)).
