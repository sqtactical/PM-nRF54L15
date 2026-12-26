[← Rev F](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# Pro Micro nRF54LM20A, bare chip (rev F)

![Both sides of the board](docs/caras.png)

> [!IMPORTANT]
> **Version 2.0.** RAW is the battery, wired to B+, as on the original Pro Micro. If you need a 5 V output there, build the [`-5V` version](../F-5V/README.en.md). On v1.0 boards (no number on the silkscreen) **never connect a battery to RAW**: [why](../../VERSIONS.en.md).

The **nRF54LM20A** (nRF54L20) soldered straight onto the board, **with no module**. It has its own USB, both crystals, the RF network, a ceramic antenna and an IPEX connector. Nothing sticks out at the bottom: it measures 18 × 33 mm.

- **Chip**: nRF54LM20A-QGAA, 6 × 6 mm QFN52.
- **Pins**: the same 24 on the outside as every other variant.
- **Status**: passes ERC and DRC with no errors. **Not built or tested.**
- **Firmware**: [Meshtastic and Jentastic](../../firmware/README.en.md#nrf54lm20a-rev-e-and-f) **build, untested**. The builds for the other variants do not work here.

> [!CAUTION]
> **The Bluetooth radio on this board is not tuned.** Nordic has not published the RF circuit for the QFN52 package yet ([Nordic's reply](https://devzone.nordicsemi.com/f/nordic-q-a/128973/nrf54lm20x-qfn-package-reference-design/570388)). The values come from the CSP98, the other package of the same chip, and are only a starting point. The network and the antenna have to be measured and tuned with a network analyser. It also has no radio certification, which a module may have.
>
> If you cannot measure RF, use [rev E](../../rev-E/E/README.en.md), which has a module.

There is also a [version without a charger](../F-NC/README.en.md).

## Pinout (USB at the top, component side)

![Pinout](docs/pinout.en.png)

| Left | Function | nRF54LM20A | | Right | Function | nRF54LM20A |
|---|---|---|---|---|---|---|
| 006 | Serial2 RX | P1.05 | | RAW | Battery +, same as B+ |  |
| 008 | Serial2 TX | P1.04 | | GND |  |  |
| GND |  |  | | RST | Reset | nRESET |
| GND |  |  | | VCC | **3.3 V** |  |
| 017 | RXEN | P1.02 | | 031 | Battery (ADC) | P1.03 (AIN7) |
| 020 | GPS TX (out of the MCU) | P1.07 | | 029 | BUSY | P1.31 |
| 022 | GPS RX (into the MCU) | P1.08 | | 002 | MISO | P2.04 |
| 024 | GPS EN | P1.09 | | 115 | MOSI | P2.02 |
| 100 | Button | P0.06 | | 113 | CS | P1.30 |
| 011 | SCL | P0.07 | | 111 | SCK | P2.01 |
| 104 | SDA | P0.08 | | 010 | DIO1 | P1.29 |
| 106 | Free | P0.04 | | 009 | Radio reset | P2.03 |

Internal: LED on P0.03 (active high) and battery/2 on P1.00 (AIN0).

**RXEN uses P1.02, which is also an NFC pin.** The firmware has to configure it as GPIO.

## RF and antenna

| Part | Initial value | Purpose |
|---|---|---|
| L2, C16, L3, C17, L4 | 3.6 nH · 1.2 pF · 4.7 nH · 1.5 pF · 3.3 nH | Matching and filter, Nordic's CSP98 values |
| R13, R14 | 0 Ω · not fitted | Select the output: ceramic antenna or IPEX |
| C19 | not fitted | Pads to tune the ceramic antenna |
| L5, C15 | 1.0 nH · 1.0 pF | RF stage supply |
| AE1 | Johanson 2450AT18A100E | 2.4 GHz ceramic antenna |
| J5 | Hirose U.FL-R-SMT-1 | IPEX connector for an external antenna |

### Choosing the ceramic antenna or IPEX

Both are fitted. A single 0 Ω resistor (0402, swappable by hand) selects one:

| Output | R13 | R14 |
|---|---|---|
| **Ceramic antenna** (default) | 0 Ω | empty |
| **IPEX** | empty | 0 Ω |

Do not fit both at once. To order the board with IPEX already selected, swap R13 for R14 in `BOM.csv` and replace the R13 line of `CPL.csv` with this one:

```
"R14","110.220000","-88.130000","Top","0.000000"
```

### Placement

It follows the nRF52840 Pro Micro arrangement: USB at the top, power below it, the chip in the middle and the antenna on the bottom edge. The 32 MHz crystal is on the opposite side from the antenna feed point, about 7 mm away.

The antenna area, bottom left, has no copper on any layer except its own feed line. Do not put metal, a battery or a display over it.

## Programming

1. **The first time you need an SWD probe** (J-Link, CMSIS-DAP or a Nordic development kit), on the `DIO` and `CLK` pads on the bottom side, plus GND and VCC.
2. That first flash already includes the bootloader. The rest goes over USB: [steps](../../firmware/README.en.md#nrf54lm20a-rev-e-and-f).

## Power

- Single-cell LiPo on **B+** and **B-**. **No reverse polarity protection**: use protected batteries.
- **Charges at 100 mA** by default. Closing the `470mA` jumper (JP1, bottom side) raises it to about 470 mA, only for batteries of 500 mAh or more and with a USB port rated for 1 A or more. If the charger gets hot, it lowers the current by itself.
- RAW and B+ are the same point: connect the battery to either one, never 5 V. It charges from USB only.

## Manufacturing

Use `fabricacion/gerbers.zip`, `BOM.csv` and `CPL.csv`: 4 layers, 1.6 mm, 48 parts. Also read the [checks before ordering](../../rev-D/D/README.en.md#check-before-ordering).

- **The nRF54LM20A-QGAA has no LCSC number**: I did not find it in their catalogue on 25 Dec 2026. DigiKey, Farnell and TME sell it; it was $5.37 each at DigiKey.
- It uses **0201** parts and a 0.4 mm pitch QFN. This is not a hand-soldering board.
- The USB pair (90 Ω) and the antenna line (50 Ω) were sized with approximate formulas. Ask for **controlled impedance** or recalculate them for your manufacturer's stack-up.

In EasyEDA Pro, open [`easyeda/PM-nRF54-F.epro2`](easyeda/PM-nRF54-F.epro2), the native project ([what to keep in mind](../../rev-D/D/README.en.md#easyeda)). You can also import `easyeda/importar-en-easyeda.zip` (KiCad 9 format).

If you downloaded it before 26/12/2026 at 19:00, get it again: the J5 antenna connector was 0.47 mm out of place. The gerbers were always right.

## Regenerate

Run `tools\build_sch.ps1` and then `tools\check.ps1`. To route again, use `tools\build_pcb.ps1`. The USB pair and the antenna line are fixed in `tools/design.py`.
