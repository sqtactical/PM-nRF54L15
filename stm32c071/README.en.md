[← Back to start](../README.en.md) · [🇪🇸 Español](README.md)

# PM-nRF54L15 · STM32C071 variant (rev C.2)

![Both sides of the board](docs/caras.png)

This is rev C (STM32, sunken USB-C and a flat bottom side) with the **Meshtastic pinout** instead of the Arduino one. On the outside it has the same pins as the [CH32V203 variant](../ch32v203/README.en.md); the USB chip is an **STM32C071G8U6**.

- **Module**: E73-2G4M54LP(15) (PCB antenna) or E73-2G4M08S1FX (IPEX connector). Same 40 pads.
- **Status**: designed and checked with ERC/DRC. **Not built or tested.**
- **nRF firmware**: the [Meshtastic and Jentastic](../firmware/README.en.md) variant builds, untested.
- **The STM32 firmware is missing.** Without it there is no serial port and no programming over USB; the nRF can only be flashed with an external probe.

## Pinout (USB at the top, component side)

![Pinout](docs/pinout.en.png)

| Left | Function | nRF54L15 | | Right | Function | nRF54L15 |
|---|---|---|---|---|---|---|
| 006 | Serial2 RX | P1.05 | | RAW | 5 V from USB or battery, after a diode | |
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

## What the firmware has to do

1. USB ↔ serial bridge (CDC) and CMSIS-DAP programmer.
2. Put the STM32 into Shutdown when there is no USB and wake it through PA0. It is always powered, so it drains the battery if it does not sleep.

## Programming

- **STM32**: with empty memory it boots into USB DFU and is flashed with STM32CubeProgrammer. If you reset it before flashing, disconnect battery and USB before trying again. The `SD`, `BT` and `RS` pads on the bottom side are SWDIO, BOOT0 and NRST.
- **nRF54L15**: with an external probe on the `DIO` and `CLK` pads, or over USB once the CMSIS-DAP firmware exists.

## Power

- Single-cell LiPo on **B+** (above RAW) and **B-** (above 006). **No reverse polarity protection**: use protected batteries.
- **Charges at 100 mA** by default. Closing the `300mA` jumper (JP1, bottom side) raises it to about 296 mA, only for batteries of 300 mAh or more.
- RAW takes 5.5 V at most. It charges from USB only, not from RAW.

## Manufacturing

Same as the [CH32V203 variant](../ch32v203/README.en.md#manufacturing), using the files in this folder: `fabricacion/gerbers.zip`, `BOM.csv` and `CPL.csv`. Also read its [checks before ordering](../ch32v203/README.en.md#check-before-ordering).

For EasyEDA, import `easyeda/importar-en-easyeda.zip` (KiCad 9 format) and check that the LCSC part numbers match `fabricacion/BOM.csv`. EasyEDA drops some of them on import. It also draws silkscreen text smaller: increase its size by 30%.
