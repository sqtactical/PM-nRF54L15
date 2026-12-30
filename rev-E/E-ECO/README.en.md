[← Rev E](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# Low-cost Pro Micro nRF54LM20A (rev E-ECO)

![Both sides of the board](docs/caras.png)

[Rev E](../E/README.en.md) adapted to **JLCPCB's economic assembly**: 2 layers, parts on one side and almost all of them without a surcharge. **The Minew module does not come fitted: you solder it.**

- **Pinout and firmware**: the same as [E](../E/README.en.md). RAW is the battery, wired to B+.
- **Status**: designed and checked with ERC/DRC. **Not built or tested.**

> [!WARNING]
> **USB may fail.** It runs at 480 Mbit/s, and on 2 layers its lines do not have the recommended impedance. About 77% of their length runs over ground, against 60% on the [E-2L](../E-2L/README.en.md). If you need dependable USB, build the 4-layer [E](../E/README.en.md).

## What changes from E

| | E | E-ECO |
|---|---|---|
| JLCPCB assembly | Standard | Economic, 2 to 50 boards |
| Layers | 4 (or 2, `-2L`) | 2 |
| Minew module | Sent to the assembler or soldered separately | **You solder it** |
| USB-C | Sunken | Sits on top: about 3.3 mm tall, sticks out 1.1 mm |
| Charger | MCP73831, 100 or 470 mA | TP4054, 100 or 400 mA |
| User / charge LED | Green / red, 0402 | White / red, 0603 |
| Parts with a surcharge | Almost all the chips | 3: USB, USB protection and regulator |

**Fixed assembly cost per order**: about $19. This is worked out from [JLCPCB's rates](https://jlcpcb.com/help/article/pcb-assembly-price) in December 2026, without parts, module, board or shipping. Their site gives the real price.

## Ordering it

1. Upload `fabricacion/gerbers.zip`: 2 layers, 1.6 mm.
2. Choose **Economic** assembly, top side, and upload `BOM.csv` and `CPL.csv`. Module U1 is left out of the list on purpose.
3. **Check the rotation of U3, U4, U5, D1, D2, J1, LED1 and LED2 in the preview.** We could not check it against JLCPCB's footprints.
4. Buy the [Minew ME54BS13](https://store.minewsemi.com/product/bluetooth-modules-nrf54lm20a-me54bs13/) module separately, with the nRF54LM20A and the **built-in antenna**.

## Soldering the module

It has 20 contacts on the sides and 60 underneath, so an ordinary soldering iron is not enough. You need hot air or a hot plate.

1. If the pads arrive without solder, apply a thin layer of paste, ideally with a stencil. If they already have some, flux is enough.
2. Place the module with the antenna towards the edge opposite the USB, lined up with the white outline. The antenna sticks out 4.2 mm from the board.
3. Heat it until it settles by itself. Do not press.
4. Before connecting anything, check that VCC and GND are not shorted.

The first flash needs an **external SWD probe**: [steps](../E/README.en.md#programming).

## Power

- Single-cell LiPo battery on **B+** and **B-**. **No reverse polarity protection**: use batteries with protection.
- **Charges at 100 mA** by default. The `400mA` jumper (bottom side) raises it to about 400 mA, only for batteries of 400 mAh or more.
- RAW and B+ are the same point: connect the battery to one of them, never 5 V.
- As on the E, the module has no capacitor next to its 3.3 V pin: there is no room.

## Regenerating

Same as the others, from this folder: `tools\build_sch.ps1`, `tools\build_pcb.ps1 -NoRoute` and `tools\export.ps1`.

## EasyEDA

In EasyEDA Pro, open [`easyeda/PM-nRF54-E-ECO.epro2`](easyeda/PM-nRF54-E-ECO.epro2), the native project ([what to keep in mind](../../rev-D/D/README.en.md#easyeda)).
