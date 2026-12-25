<div align="center">

[🇪🇸 Español](README.md) · **🇬🇧 English**

# 📡 PM‑nRF54L15

**A Pro Micro nRF52840, but with an nRF54L15.**<br>
Pin-compatible board for Meshtastic nodes, with USB‑C, LiPo charging and an on-board programmer.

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
- 🧠 **nRF54L15** in an Ebyte E73 module, with an IPEX connector or a built-in antenna.
- ⚡ **USB‑C sunk into the board**, as on the Pro Micro.
- 🔋 **LiPo charging** at 100 mA, or about 300 mA by closing a solder jumper. There are also [versions without a charger](#-without-the-battery-charger).
- 🛠️ **Meant to be flashed over USB**: a second chip acts as SWD programmer and serial port.
- 📏 **Flat bottom side**, with no components.

## 🔀 Pick a variant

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

**If in doubt, use the CH32V203.** More people already use its firmware. The STM32C071 needs no jumpers to be flashed, and its firmware is part of this project.

### 🔋 Without the battery charger

If you won't charge the battery from the board, each variant has a version without that part, with the same pins and the same firmware:

| | [**CH32V203 without charger**](ch32v203-sin-cargador/README.en.md) | [**STM32C071 without charger**](stm32c071-sin-cargador/README.en.md) |
|---|---|---|
| Revision | D-NC | C.2-NC |
| Parts to assemble | 24 instead of 30 | 23 instead of 29 |

B+ and B- still power the board, but **USB does not charge the battery**.

### 🆕 With native USB: nRF54LM20A

The **nRF54LM20A** (nRF54L20) has USB built in, so no second chip is needed. There are two boards:

| | [**Rev F, bare chip**](nrf54lm20a-chip/README.en.md) | [**Rev E, with a module**](nrf54lm20a/README.en.md) |
|---|---|---|
| What it carries | nRF54LM20A-QGAA, ceramic antenna or IPEX | Minew ME54BS13 module |
| Bluetooth radio | **Not tuned**: it has to be measured | The module's |
| Size | 18 × 33 mm | The antenna sticks out 4.2 mm |
| Parts to assemble | 48 | 27 |
| Without charger | [Rev F-NC](nrf54lm20a-chip-sin-cargador/README.en.md), 42 parts | [Rev E-NC](nrf54lm20a-sin-cargador/README.en.md), 21 parts |

**Neither has firmware yet**, and the first flash needs an external SWD probe. If you want something further along today, pick one of the nRF54L15 boards.

## 📌 Pinout

<img src="ch32v203/docs/pinout.en.png" alt="Pinout of the CH32V203 variant" width="100%">

The coloured box is the pin name on the Pro Micro nRF52840 (`006` = P0.06, `104` = P1.04). The actual nRF54L15 pin is shown below each function.

All variants are identical on the outside. Inside, these pins differ between the two nRF54L15 ones, so **each one needs its own build**:

| Signal | CH32V203 | STM32C071 |
|---|---|---|
| Battery (pin 031) | P1.13 / AIN6 | P1.14 / AIN7 |
| BUSY (pin 029) | P1.12 | P1.13 |
| Console, nRF TX | P1.04 | P1.12 |
| Console, nRF RX | P1.14 | P1.11 |

<details>
<summary><b>Differences from a Pro Micro nRF52840</b></summary>

- The 3 centre pads (101, 102 and 107) are missing, because the module sits there. This affects the E‑ink display and the encoder on some boards.
- VCC is always on. On the original it can be switched off with P0.13.
- RAW takes 5.5 V at most, and no signal pin is 5 V tolerant.

</details>

## 🧩 How it works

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
> - The E73 module has to be reserved at JLCPCB beforehand with "Pre-order".
> - Check part rotations in the assembly preview.
> - Print the board at 1:1 scale and compare it with your module and your Pro Micro.
> - The USB connector drawing recommends a 0.8 mm board; this one is 1.6 mm. Order a sample first.

## 💾 Flash it

With the CH32V203 variant:

1. **USB chip, once only.** Close the `BOOT` jumper, plug in USB and flash [DAPLink](https://github.com/XIVN1987/DAPLink) with WCHISPTool.
2. **Blank nRF54L15.** Over the same USB port, flash [this board's firmware](firmware/README.en.md), which already includes the bootloader, with [pyOCD](https://github.com/pyocd/pyOCD).
3. **From then on**, over serial or Bluetooth.

The full steps and known risks are in the [variant's README](ch32v203/README.en.md#programming).

## 🚧 What's left

- [x] Schematic and board for both variants
- [x] Gerbers, BOM and CPL
- [x] [Meshtastic and Jentastic](firmware/README.en.md) variant for this board: it builds
- [x] Bootloader with this board's pins: it builds
- [x] [STM32C071 firmware](stm32c071/firmware/README.en.md): passes its tests in a simulator
- [ ] Build and test the first board, and the firmware on it
- [x] Schematic and board for rev E and F (nRF54LM20A)
- [ ] Firmware and bootloader for rev E and F
- [ ] Tune the rev F RF network with an analyser
- [ ] Port OxiMesh ([plan, in Spanish](firmware/oximesh-plan.md))

## 📁 Folders

```text
ch32v203/    Recommended variant (rev D)
stm32c071/   STM32 variant (rev C.2)
nrf54lm20a-chip/   Bare nRF54LM20A, native USB (rev F)
nrf54lm20a/   nRF54LM20A on a Minew module, native USB (rev E)
*-sin-cargador/   The same boards, without the battery charger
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
