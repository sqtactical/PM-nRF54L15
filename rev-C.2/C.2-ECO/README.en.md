[← Rev C.2](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# PM-nRF54L15 · low-cost C.2 (rev C.2-ECO)

![Both sides of the board](docs/caras.png)

[Rev C.2](../C.2/README.en.md) adapted to **JLCPCB's economic assembly**: 2 layers, parts on one side and almost all of them basic. **The nRF module does not come fitted: you solder it.**

- **Pinout and firmware**: the same as [C.2](../C.2/README.en.md). RAW is the battery, wired to B+.
- **Status**: designed and checked with ERC/DRC. **Not built or tested.**

## What changes from C.2

| | C.2 | C.2-ECO |
|---|---|---|
| JLCPCB assembly | Standard | Economic, 2 to 50 boards |
| Layers | 4 (or 2, `-2L`) | 2 |
| nRF module | Fitted by JLCPCB | **You solder it** |
| USB-C | Sunken | Sits on top: about 3.3 mm tall, sticks out 1.1 mm |
| Charger | MCP73831, 100 or 470 mA | TP4054, 100 or 400 mA |
| User / charge LED | Green / red, 0402 | White / red, 0603 |
| Non-basic parts | Almost all the chips | 4: STM32, USB, USB protection and regulator |

**Fixed assembly cost per order**: about $22, against about $64 for C.2. This is worked out from [JLCPCB's rates](https://jlcpcb.com/help/article/pcb-assembly-price) in December 2026, without parts, board or shipping. Their site gives the real price.

## Ordering it

1. Upload `fabricacion/gerbers.zip`: 2 layers, 1.6 mm.
2. Choose **Economic** assembly, top side, and upload `BOM.csv` and `CPL.csv`. Module U1 is left out of the list on purpose.
3. **Check the rotation of U2, U3, U4, U5, D1, D2, J1, LED1 and LED2 in the preview.** We could not check it against JLCPCB's footprints.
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

In EasyEDA Pro, open [`easyeda/PM-nRF54-C.2-ECO.epro2`](easyeda/PM-nRF54-C.2-ECO.epro2), the native project ([what to keep in mind](../../rev-D/D/README.en.md#easyeda)).
