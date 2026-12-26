[← Rev E](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# Pro Micro nRF54LM20A (rev E)

![Both sides of the board](docs/caras.png)

> [!IMPORTANT]
> **Version 2.0.** RAW is the battery, wired to B+, as on the original Pro Micro. If you need a 5 V output there, build the [`-5V` version](../E-5V/README.en.md). On v1.0 boards (no number on the silkscreen) **never connect a battery to RAW**: [why](../../VERSIONS.en.md).

The same board with the **nRF54LM20A** (the commercial name of the nRF54L20). This chip **has its own USB**, so the second chip is gone. The module is the [Minew ME54BS13](https://en.minewsemi.com/bluetooth-module/nrf54lm20a-me54bs13) instead of the Ebyte one.

- **Pins**: the same 24 on the outside as rev C.2 and D. Inside, all of them change.
- **Memory**: 2 MB of flash and 512 KB of RAM.
- **Antenna**: the one on the module, which sticks out 4.2 mm past the bottom edge of the board. There is no IPEX connector version.
- **Status**: passes ERC and DRC with no errors. **Not built or tested.**
- **Firmware**: [Meshtastic and Jentastic](../../firmware/README.en.md#nrf54lm20a-rev-e-and-f) **build, untested**. The builds for the other variants do not work here.

There is also a [version without a charger](../E-NC/README.en.md).

## Pinout (USB at the top, component side)

![Pinout](docs/pinout.en.png)

| Left | Function | nRF54LM20A | | Right | Function | nRF54LM20A |
|---|---|---|---|---|---|---|
| 006 | Serial2 RX | P1.16 | | RAW | Battery +, same as B+ |  |
| 008 | Serial2 TX | P1.17 | | GND |  |  |
| GND |  |  | | RST | Reset | nRESET |
| GND |  |  | | VCC | **3.3 V** |  |
| 017 | RXEN | P2.00 | | 031 | Battery (ADC) | P1.30 (AIN2) |
| 020 | GPS TX (out of the MCU) | P1.19 | | 029 | BUSY | P1.04 |
| 022 | GPS RX (into the MCU) | P1.18 | | 002 | MISO | P2.04 |
| 024 | GPS EN | P1.26 | | 115 | MOSI | P2.02 |
| 100 | Button | P1.23 | | 113 | CS | P1.00 |
| 011 | SCL | P0.07 | | 111 | SCK | P2.01 |
| 104 | SDA | P0.08 | | 010 | DIO1 | P1.06 |
| 106 | Free | P1.15 | | 009 | Radio reset | P0.01 |

Internal: LED on P2.08 (active high) and battery/2 on P1.29 (AIN3).

The radio uses SPIM00, I2C uses TWIM30 and both serial ports are on P1. DIO1, BUSY and the button are on P1, which supports interrupts.

## Programming

1. **The first time you need an SWD probe** (J-Link, CMSIS-DAP or a Nordic development kit). A blank chip does not boot over USB. Connect `DIO`, `CLK`, GND and VCC; the first two are pads on the bottom side.
2. That first flash already includes the bootloader. The rest goes over USB: [steps](../../firmware/README.en.md#nrf54lm20a-rev-e-and-f).

nRF54LM20 support is not merged into Meshtastic yet. This board's firmware relies on a branch under review: [#12130](https://github.com/meshtastic/firmware/pull/12130).

## Power

- Single-cell LiPo on **B+** and **B-**. **No reverse polarity protection**: use protected batteries.
- **Charges at 100 mA** by default. Closing the `470mA` jumper (JP1, bottom side) raises it to about 470 mA, only for batteries of 500 mAh or more and with a USB port rated for 1 A or more. If the charger gets hot, it lowers the current by itself.
- RAW and B+ are the same point: connect the battery to either one, never 5 V. It charges from USB only.

## Manufacturing

Use `fabricacion/gerbers.zip`, `BOM.csv` and `CPL.csv`: 4 layers, 1.6 mm, 27 parts. Also read the [checks before ordering](../../rev-D/D/README.en.md#check-before-ordering).

> [!IMPORTANT]
> - **The module has no LCSC number in the BOM.** It is sold at the [Minew store](https://store.minewsemi.com/product/bluetooth-modules-nrf54lm20a-me54bs13/) ($7 on 25 Dec 2026). You would have to send it to the assembler or solder it yourself.
> - Confirm with Minew that it ships with the **on-board antenna** enabled.
> - The module's side pads extend 0.45 mm past the body instead of the 0.75 mm in Minew's footprint. Otherwise they would touch the Pro Micro pins.
> - Capacitors do not fit next to the 3.3 V pin. It is fed from the inner plane, with the capacitors above the module.
> - The USB pair was sized for about 90 Ω with approximate formulas. Ask for **controlled impedance** or recalculate it for your manufacturer's stack-up.

In EasyEDA Pro, open [`easyeda/PM-nRF54-E.epro2`](easyeda/PM-nRF54-E.epro2), the native project ([what to keep in mind](../../rev-D/D/README.en.md#easyeda)). You can also import `easyeda/importar-en-easyeda.zip` (KiCad 9 format).

## Regenerate

Run `tools\build_sch.ps1` and then `tools\check.ps1`. To route again, use `tools\build_pcb.ps1`. The USB pair is fixed in `tools/design.py`.
