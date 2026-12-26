[← Rev C.2](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# PM-nRF54L15 · STM32C071 variant (rev C.2)

![Both sides of the board](docs/caras.png)

> [!IMPORTANT]
> **Version 2.0.** RAW is the battery, wired to B+, as on the original Pro Micro. If you need a 5 V output there, build the [`-5V` version](../C.2-5V/README.en.md). On v1.0 boards (no number on the silkscreen) **never connect a battery to RAW**: [why](../../VERSIONS.en.md).

This is rev C (STM32, sunken USB-C and a flat bottom side) with the **Meshtastic pinout** instead of the Arduino one. On the outside it has the same pins as the [CH32V203 variant](../../rev-D/D/README.en.md); the USB chip is an **STM32C071G8U6**.

- **Module**: E73-2G4M54LP(15) (PCB antenna) or E73-2G4M08S1FX (IPEX connector). Same 40 pads.
- **Status**: designed and checked with ERC/DRC. **Not built or tested.**
- **nRF firmware**: the [Meshtastic and Jentastic](../../firmware/README.en.md) variant builds, untested.
- **STM32 firmware**: [written](firmware/README.en.md) and tested in a simulator, not on a board.

## Pinout (USB at the top, component side)

![Pinout](docs/pinout.en.png)

| Left | Function | nRF54L15 | | Right | Function | nRF54L15 |
|---|---|---|---|---|---|---|
| 006 | Serial2 RX | P1.05 | | RAW | Battery +, same as B+ | |
| 008 | Serial2 TX | P1.06 | | GND | | |
| GND | | | | RST | Reset | nRESET |
| GND | | | | VCC | **3.3 V** | |
| 017 | RXEN | P2.03 | | 031 | Battery (ADC) | P1.14 (AIN7) |
| 020 | GPS TX (MCU output) | P1.07 | | 029 | BUSY | P1.13 |
| 022 | GPS RX (MCU input) | P1.08 | | 002 | MISO | P2.04 |
| 024 | GPS EN | P2.08 | | 115 | MOSI | P2.02 |
| 100 | Button | P0.01 | | 113 | CS | P1.10 |
| 011 | SCL | P0.04 | | 111 | SCK | P2.01 |
| 104 | SDA | P0.03 | | 010 | DIO1 | P1.09 |
| 106 | Free | P0.00 | | 009 | Radio reset | P2.07 |

Internal nRF pins: LED on P2.00 (active high), battery/2 on P1.04 (AIN0), console to the STM32 on P1.12 (nRF TX) and P1.11 (nRF RX).

## STM32 connections

| Pin | Function |
|---|---|
| PB6 / PB7 | TX / RX to the nRF |
| PA2 / PA3 | nRF SWDIO / SWCLK |
| PB8 | nRF nRESET, open drain |
| PA0 | USB detection (WKUP1) |

## Programming

- **STM32**: with empty memory it boots into USB DFU and is flashed with STM32CubeProgrammer ([steps](firmware/README.en.md#flash-it)). If you reset it before flashing, disconnect battery and USB before trying again. The `SD`, `BT` and `RS` pads on the bottom side are SWDIO, BOOT0 and NRST.
- **nRF54L15**: over USB, once the STM32 is flashed, or with an external probe on the `DIO` and `CLK` pads.

## Power

- Single-cell LiPo on **B+** (above RAW) and **B-** (above 006). **No reverse polarity protection**: use protected batteries.
- **Charges at 100 mA** by default. Closing the `470mA` jumper (JP1, bottom side) raises it to about 470 mA, only for batteries of 500 mAh or more and with a USB port rated for 1 A or more. If the charger gets hot, it lowers the current by itself.
- RAW and B+ are the same point: connect the battery to either one, never 5 V. It charges from USB only.

## Manufacturing

Same as the [CH32V203 variant](../../rev-D/D/README.en.md#manufacturing), using the files in this folder: `fabricacion/gerbers.zip`, `BOM.csv` and `CPL.csv`. Also read its [checks before ordering](../../rev-D/D/README.en.md#check-before-ordering).

In EasyEDA Pro, open [`easyeda/PM-nRF54-C.2.epro2`](easyeda/PM-nRF54-C.2.epro2), the native project ([what to keep in mind](../../rev-D/D/README.en.md#easyeda)). You can also import `easyeda/importar-en-easyeda.zip` (KiCad 9 format) and check that the LCSC part numbers match `fabricacion/BOM.csv`. EasyEDA drops some of them on import. It also draws silkscreen text smaller: increase its size by 30%.
