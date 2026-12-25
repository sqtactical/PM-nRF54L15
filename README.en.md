<div align="center">

[🇪🇸 Español](README.md) · **🇬🇧 English**

# 📡 PM‑nRF54L15

**A Pro Micro nRF52840, but with an nRF54.**<br>
Pin-compatible boards for Meshtastic nodes, with USB‑C and LiPo charging.<br>
With an nRF54L15 and an on-board programmer, or an nRF54LM20A and native USB.<br>
Plus a complete node, with the LR2021 radio already on the board.

![Status](https://img.shields.io/badge/status-not%20built%20or%20tested-orange)
![Meshtastic](https://img.shields.io/badge/Meshtastic-builds,%20untested-yellow)
![KiCad](https://img.shields.io/badge/KiCad-10-314CB0?logo=kicad&logoColor=white)
![PCB](https://img.shields.io/badge/PCB-4%20layers%20·%2018×33%20mm-2ea44f)
[![License](https://img.shields.io/badge/license-CERN--OHL--S--2.0-blue)](LICENSE)

<img src="docs/hero.png" alt="Render of the PM-nRF54L15 board seen from both ends" width="100%">

[Variants](#-pick-a-variant) · [Pinout](#-pinout) · [Build it](#-build-it) · [Flash it](#-flash-it) · [What's left](#-whats-left)

</div>

> [!WARNING]
> This design has **not been built or tested**. The schematics and boards pass ERC and DRC with no errors, but nobody has assembled one yet. If you order boards, start with a few.

## ✨ What you get

- 🔌 **Same footprint as the Pro Micro nRF52840** (nice!nano, SuperMini): rows 15.24 mm apart and the pin functions of the `nrf52_promicro_diy_tcxo` variant, the one used by [fakeTec](https://github.com/sqtactical/FakeTec_2.4G) boards.
- 🧠 **nRF54L15** in an Ebyte E73 module, or **nRF54LM20A** (nRF54L20), as a module or a bare chip.
- 📶 **Built-in antenna or IPEX**: set by the E73 module you fit, or by one resistor on [rev F](nrf54lm20a-chip/README.en.md#choosing-the-ceramic-antenna-or-ipex).
- ⚡ **USB‑C sunk into the board**, as on the Pro Micro.
- 🔋 **LiPo charging** at 100 mA, or about 470 mA by closing a solder jumper (batteries of 500 mAh or more and a 1 A USB port). There are also [versions without a charger](#-pick-a-variant).
- 🛠️ **Meant to be flashed over USB**: on the nRF54L15 boards, a second chip acts as SWD programmer and serial port.
- 🚀 **[MaxMicro](#-maxmicro-charging-up-to-2-a)**: versions that charge at up to 2 A.
- 📻 **[Node with LR2021](#-node-with-lr2021-radio-included)**: with the LoRa radio already soldered underneath.
- 📏 **Flat bottom side**, with no components, except on the MaxMicro and the node with LR2021.

## 🔀 Pick a variant

| Board | Chip | USB | Meshtastic firmware | Parts | Without charger |
|---|---|---|---|---|---|
| ⭐ [**Rev D**](ch32v203/README.en.md) | nRF54L15, E73 module | CH32V203 | Builds, untested | 30 | [D-NC](ch32v203-sin-cargador/README.en.md), 24 |
| [**Rev C.2**](stm32c071/README.en.md) | nRF54L15, E73 module | STM32C071 | Builds, untested | 29 | [C.2-NC](stm32c071-sin-cargador/README.en.md), 23 |
| [**Rev E**](nrf54lm20a/README.en.md) | nRF54LM20A, Minew module | Native | Builds, untested | 27 | [E-NC](nrf54lm20a-sin-cargador/README.en.md), 21 |
| [**Rev F**](nrf54lm20a-chip/README.en.md) | nRF54LM20A, bare chip | Native | Builds, untested | 48 | [F-NC](nrf54lm20a-chip-sin-cargador/README.en.md), 42 |
| [**Rev G**](e80-lr2021/README.en.md), with LR2021 radio | nRF54L15, E73 module | CH32V203 | Builds, untested | 36 | None |

**If in doubt, use rev D.** If you have no carrier board and want the radio included, see [rev G](#-node-with-lr2021-radio-included), which **does not plug into a Pro Micro socket**.

The versions without a charger have the same pins and the same firmware: B+ and B- still power the board, but **USB does not charge the battery**.

### ⚡ MaxMicro: charging up to 2 A

<img src="maxmicro-ch32v203/docs/caras.png" alt="Both sides of the MaxMicro rev D, with the charger underneath" width="70%">

The same boards with a switching charger on the bottom side: **0.5 A by default, and 1 A or 2 A with a jumper**. Size, pins and firmware do not change.

| Board | Based on | Chip | Parts |
|---|---|---|---|
| [**MaxMicro D**](maxmicro-ch32v203/README.en.md) | [Rev D](ch32v203/README.en.md) | nRF54L15 and CH32V203 | 36 |
| [**MaxMicro C.2**](maxmicro-stm32c071/README.en.md) | [Rev C.2](stm32c071/README.en.md) | nRF54L15 and STM32C071 | 35 |
| [**MaxMicro E**](maxmicro-nrf54lm20a/README.en.md) | [Rev E](nrf54lm20a/README.en.md) | nRF54LM20A module | 33 |
| [**MaxMicro F**](maxmicro-nrf54lm20a-chip/README.en.md) | [Rev F](nrf54lm20a-chip/README.en.md) | bare nRF54LM20A | 54 |

In return, they have parts **on both sides** and stick out 1 to 1.5 mm underneath. At 2 A you need a battery of 2000 mAh or more and a 3 A USB charger.

### 📻 Node with LR2021: radio included

<img src="e80-lr2021/docs/caras.png" alt="Both sides of rev G, with the LR2021 module underneath" width="70%">

[**Rev G**](e80-lr2021/README.en.md) is rev D with an **Ebyte E80 (LR2021)** module soldered on the bottom side: 868/915 MHz and 2.4 GHz in 18 × 33 mm. It has 36 parts and its [firmware](firmware/README.en.md) builds, untested.

| | Rev D | Rev G |
|---|---|---|
| LoRa radio | On the carrier board | **On the board itself**, with one IPEX per band |
| Connection | Pro Micro holes | Pads on top, for soldering wires |
| Pro Micro carrier board | Compatible | **Not compatible** |
| Battery reading | Divider on the carrier board | Its own divider |
| Assembly | One side | Both sides; sticks out about 3 mm underneath |

The pads provide battery, 3.3 V, GPS, I2C, serial, button and SWD ([pinout](e80-lr2021/README.en.md#pads-usb-at-the-top-component-side)). The E80 module has to be bought separately and its antenna switch is still to be confirmed: read [what to check before ordering](e80-lr2021/README.en.md#check-before-ordering).

### 🔌 With a second USB chip: nRF54L15

<img src="docs/variantes.png" alt="The two variants, CH32V203 and STM32C071" width="100%">

The nRF54L15 has no USB, so it needs a second chip. That chip is what differs between the two:

| | ⭐ [**CH32V203**](ch32v203/README.en.md) | [**STM32C071**](stm32c071/README.en.md) |
|---|---|---|
| Revision | D | C.2 |
| USB chip firmware | **Already exists**: [DAPLink](https://github.com/XIVN1987/DAPLink) | [Our own](stm32c071/firmware/README.en.md), untested on a board |
| Chip price¹ | **$0.72** | $2.91 |
| On battery | **Off and isolated from the nRF** | Its firmware powers it down |
| Battery reading | Divider on the carrier board (pin 031) | Pin 031, plus a divider on this board |
| Parts to assemble | 30 | **29** |
| First flash of the USB chip | `BOOT` jumper + USB | Straight over USB, while its memory is empty |

¹ Unit price at JLCPCB on 25 December 2026.

More people already use the CH32V203's firmware. The STM32C071 needs no jumpers to be flashed, and its firmware is part of this project.

### 🆕 With native USB: nRF54LM20A

<img src="nrf54lm20a-chip/docs/caras.png" alt="Both sides of rev F, with the bare nRF54LM20A" width="70%">

The **nRF54LM20A** (nRF54L20) has USB built in, so no second chip is needed. There are two boards:

| | [**Rev F, bare chip**](nrf54lm20a-chip/README.en.md) | [**Rev E, with a module**](nrf54lm20a/README.en.md) |
|---|---|---|
| What it carries | nRF54LM20A-QGAA, ceramic antenna or IPEX | Minew ME54BS13 module |
| Bluetooth radio | **Not tuned**: it has to be measured | The module's |
| Size | 18 × 33 mm | The antenna sticks out 4.2 mm |
| Where to buy it | DigiKey, Farnell or TME; not at LCSC | Minew; out of stock at LCSC |

[Meshtastic and Jentastic](firmware/README.en.md) **build for both, untested**, and the first flash needs an external SWD probe. They rely on support not yet merged into Meshtastic: if you want something further along today, pick one of the nRF54L15 boards.

## 📌 Pinout

<img src="ch32v203/docs/pinout.en.png" alt="Pinout of the CH32V203 variant" width="100%">

The coloured box is the pin name on the Pro Micro nRF52840 (`006` = P0.06, `104` = P1.04). The actual nRF54L15 pin is shown below each function.

All variants are identical on the outside, except the [node with LR2021](e80-lr2021/README.en.md). The internal pins of rev E and F are in their own READMEs. Inside, these pins differ between the two nRF54L15 ones, so **each one needs its own build**:

| Signal | CH32V203 | STM32C071 |
|---|---|---|
| Battery (pin 031) | P1.13 / AIN6 | P1.14 / AIN7 |
| BUSY (pin 029) | P1.12 | P1.13 |
| Console, nRF TX | P1.04 | P1.12 |
| Console, nRF RX | P1.14 | P1.11 |

<details>
<summary><b>Differences from a Pro Micro nRF52840</b></summary>

- The 3 centre pads (101, 102 and 107) are missing, because the module or the chip sits there. This affects the E‑ink display and the encoder on some boards.
- VCC is always on. On the original it can be switched off with P0.13.
- RAW takes 5.5 V at most, and no signal pin is 5 V tolerant.

</details>

## 🧩 How it works

On rev D, C.2 and G. On D and C.2 the radio is on the carrier board; on G it is on the board itself. On rev E and F, USB goes straight to the nRF54LM20A.

```mermaid
flowchart LR
    USB[USB-C] --> CHIP["USB chip<br>CH32V203 or STM32C071"]
    CHIP -- SWD --> NRF[nRF54L15]
    CHIP -- Serial --> NRF
    USB --> CHG[MCP73831 charger] --> BAT[(LiPo)]
    USB --> REG[3.3 V regulator]
    BAT --> REG --> NRF
    NRF -- SPI --> RADIO[LoRa radio]
    NRF --> GPS[GPS, I2C and button]
```

## 🏭 Build it

Each variant has its own `fabricacion/` folder:

| File | What for |
|---|---|
| `gerbers.zip` | The board: 4 layers, 1.6 mm |
| `BOM.csv` and `CPL.csv` | Assembly, with LCSC part numbers |
| `esquema.pdf` | The schematic, viewable without KiCad |

Using EasyEDA Pro? Import `easyeda/importar-en-easyeda.zip` as a KiCad project.

> [!IMPORTANT]
> - Rev D, C.2 and G: the E73 module has to be reserved at JLCPCB beforehand with "Pre-order".
> - Rev G: JLCPCB has no E80 in stock. Buy it separately and solder it yourself.
> - Rev E and F: the Minew module or the nRF54LM20A has to be bought separately and sent to the assembler.
> - Rev F: the radio is not tuned. Read its [warning](nrf54lm20a-chip/README.en.md) before ordering.
> - Check part rotations in the assembly preview.
> - Print the board at 1:1 scale and compare it with your module and your Pro Micro.
> - The USB connector drawing recommends a 0.8 mm board; this one is 1.6 mm. Order a sample first.

## 💾 Flash it

With the CH32V203 variant:

1. **USB chip, once only.** Close the `BOOT` jumper, plug in USB and flash [DAPLink](https://github.com/XIVN1987/DAPLink) with WCHISPTool.
2. **Blank nRF54L15.** Over the same USB port, flash [this board's firmware](firmware/README.en.md), which already includes the bootloader, with [pyOCD](https://github.com/pyocd/pyOCD).
3. **From then on**, over serial or Bluetooth.

The full steps and known risks are in the [variant's README](ch32v203/README.en.md#programming).

Rev G is flashed like the CH32V203 variant, with its own firmware (`promicro_nrf54l15_e80`).

The STM32C071 variant is also flashed the same way, but it needs [its firmware](stm32c071/firmware/README.en.md) first. Rev E and F need an **external SWD probe** the first time; after that they update over USB ([steps](firmware/README.en.md#nrf54lm20a-rev-e-and-f)).

## 🚧 What's left

- [x] Schematic and board for all four variants, with and without charger
- [x] MaxMicro: all four, with an up to 2 A charger
- [x] Rev G, the node with LR2021: schematic and board
- [x] Gerbers, BOM and CPL
- [x] [Meshtastic and Jentastic](firmware/README.en.md) variant for rev D, C.2 and G: it builds
- [x] Bootloader for rev D, C.2 and G: it builds
- [x] [STM32C071 firmware](stm32c071/firmware/README.en.md): passes its tests in a simulator
- [x] Meshtastic, Jentastic and bootloader for rev E and F: they build
- [ ] Build and test the first board, and the firmware on it
- [ ] Measure charging, heat and noise on the MaxMicro
- [ ] Confirm the E80 antenna switch on rev G
- [ ] Tune the rev F RF network with an analyser
- [ ] Port OxiMesh ([plan, in Spanish](firmware/oximesh-plan.md))

## 📁 Folders

```text
ch32v203/    Recommended variant (rev D)
stm32c071/   STM32 variant (rev C.2)
nrf54lm20a-chip/   Bare nRF54LM20A, native USB (rev F)
nrf54lm20a/   nRF54LM20A on a Minew module, native USB (rev E)
*-sin-cargador/   The same boards, without the battery charger
maxmicro-*/   The same boards, with an up to 2 A charger underneath
e80-lr2021/   Rev D with an LR2021 radio underneath and pads instead of holes (rev G)
  ├─ hardware/      KiCad 10 project
  ├─ fabricacion/   Gerbers, BOM, CPL and schematic PDF
  ├─ easyeda/       File to import into EasyEDA Pro
  ├─ docs/          Images
  └─ tools/         Scripts that generate the schematic and the board
firmware/    Patches for Meshtastic, Jentastic and the bootloader
```

## 📄 License

Copyright © 2026 sqtactical. This design is released under the [CERN-OHL-S-2.0](LICENSE) license. The patches in `firmware/` follow [each project's license](firmware/README.en.md#license).

You may use, make, modify and sell it. If you distribute boards or a modified version, you must publish the complete design under the same license and keep these notices. It comes **without any warranty**.

Source location: <https://github.com/sqtactical/PM-nRF54L15>

<sub>The renders use simplified models for the module, the USB connector and some chips. Black is only a suggestion. Independent project, not affiliated with Meshtastic, Nordic, Ebyte or Minew.</sub>
