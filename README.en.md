<div align="center">

[🇪🇸 Español](README.md) · **🇬🇧 English**

# 📡 PM‑nRF54L15

**A Pro Micro nRF52840, but with an nRF54.**<br>
18 × 33 mm boards for Meshtastic nodes, with USB‑C and LiPo charging.<br>
They plug in where your Pro Micro nRF52840 used to go.

![Status](https://img.shields.io/badge/status-not%20built%20or%20tested-orange)
![Meshtastic](https://img.shields.io/badge/Meshtastic-builds,%20untested-yellow)
![KiCad](https://img.shields.io/badge/KiCad-10-314CB0?logo=kicad&logoColor=white)
[![License](https://img.shields.io/badge/license-CERN--OHL--S--2.0-blue)](LICENSE)

<img src="docs/hero.png" alt="Rev D, MaxMicro D, rev F and rev G at the same scale" width="100%">

[Pick a board](#-pick-your-board) · [Pinout](#-pinout) · [Build it](#-build-it) · [Flash it](#-flash-it) · [Status](#-status) · [Versions](VERSIONS.en.md)

</div>

> [!WARNING]
> **Nobody has built or tested any of these boards yet.** They pass KiCad's checks with no errors, but they have [known faults](VERSIONS.en.md#changes). If you order, start with a few.

> [!CAUTION]
> **Did you order boards before v2.0?** Those are the ones with no version number on the silkscreen. **Never connect a battery to their RAW pin**: it would be overcharged, with a risk of fire. Use B+ and B-. [What to do with them](VERSIONS.en.md#do-you-have-a-v10-board).

## 🔀 Pick your board

| I want… | Board |
|---|---|
| To replace a Pro Micro nRF52840 with no fuss | ⭐ [**Rev D**](ch32v203/README.en.md) |
| To charge a large battery faster, at up to 2 A | [**MaxMicro D**](maxmicro/ch32v203/README.en.md) |
| Cheap JLCPCB assembly, soldering the module myself | [**Rev D-ECO**](ch32v203-economica/README.en.md) or [**C.2-ECO**](stm32c071-economica/README.en.md) |
| A complete node, with the LoRa radio included | [**Rev G**](e80-lr2021/README.en.md). It does not plug into a Pro Micro socket |
| Native USB, with no second chip | [**Rev E**](nrf54lm20a/README.en.md), with a module, or [**rev F**](nrf54lm20a-chip/README.en.md), with the bare chip |

**If in doubt, rev D.** These are all of them:

| Board | Micro | USB | Charging | Parts |
|---|---|---|---|---|
| ⭐ [**D**](ch32v203/README.en.md) | nRF54L15, Ebyte E73 module | CH32V203 | 100 or 470 mA | 30 |
| [**D-ECO**](ch32v203-economica/README.en.md), low cost | nRF54L15, Ebyte E73 module | CH32V203 | 100 or 400 mA | 30 |
| [**C.2**](stm32c071/README.en.md) | nRF54L15, Ebyte E73 module | STM32C071 | 100 or 470 mA | 29 |
| [**C.2-ECO**](stm32c071-economica/README.en.md), low cost | nRF54L15, Ebyte E73 module | STM32C071 | 100 or 400 mA | 29 |
| [**E**](nrf54lm20a/README.en.md) | nRF54LM20A, Minew module | Native | 100 or 470 mA | 27 |
| [**F**](nrf54lm20a-chip/README.en.md) | nRF54LM20A, bare chip | Native | 100 or 470 mA | 48 |
| [**G**](e80-lr2021/README.en.md), with LR2021 radio | nRF54L15, Ebyte E73 module | CH32V203 | 100 or 470 mA | 36 |
| [**MaxMicro D**](maxmicro/ch32v203/README.en.md) | Same as D | CH32V203 | 0.5, 1 or 2 A | 41 |
| [**MaxMicro C.2**](maxmicro/stm32c071/README.en.md) | Same as C.2 | STM32C071 | 0.5, 1 or 2 A | 37 |
| [**MaxMicro E**](maxmicro/nrf54lm20a/README.en.md) | Same as E | Native | 0.5, 1 or 2 A | 36 |
| [**MaxMicro F**](maxmicro/nrf54lm20a-chip/README.en.md) | Same as F | Native | 0.5, 1 or 2 A | 56 |

You set the current with a solder jumper; if you leave it alone, you get the lowest one. Check how much your battery accepts.

### 🔖 Versions of each board

They share pins and firmware with the normal one. The full name is on the bottom side of every board.

| In the name | What changes | Where it is |
|---|---|---|
| *(nothing)* | RAW is the battery, as on the Pro Micro nRF52840. **If in doubt, this one** | The board's own folder |
| **`-5V`** | RAW outputs about 4.7 V when USB is connected. Does not replace a Pro Micro | `5v/`, on all except G and the low-cost ones |
| **`-NC`** | No charger: USB does not charge the battery | [D](ch32v203-sin-cargador/README.en.md), [C.2](stm32c071-sin-cargador/README.en.md), [E](nrf54lm20a-sin-cargador/README.en.md) and [F](nrf54lm20a-chip-sin-cargador/README.en.md) |
| **`-2L`** | 2 layers instead of 4: cheaper, and experimental | `2capas/`, on C.2, C.2-NC, D-NC, D-ECO, E and E-NC. [Read this first](VERSIONS.en.md#2-layer-versions) |

### 💶 Low cost: D-ECO and C.2-ECO

<img src="ch32v203-economica/docs/caras.png" alt="Both sides of the D-ECO, with the USB connector sitting on top" width="65%">

D and C.2 adapted to JLCPCB's economic assembly. Same pins and same firmware.

- **You solder the nRF module yourself**, with hot air or a hot plate: its contacts are underneath.
- Assembly has fixed costs of about $22 to $25 per order, against about $64 for the normal ones. Parts, board and shipping are not included.
- The USB connector sits on top, so they are taller on that side.

| | [**D-ECO**](ch32v203-economica/README.en.md) | [**C.2-ECO**](stm32c071-economica/README.en.md) |
|---|---|---|
| Layers | 4, or [2 on the `-2L`](ch32v203-economica/2capas/) | 2 |
| Parts with a surcharge at JLCPCB | 5 | 4 |
| USB chip firmware | DAPLink, already exists | Our own, tested only in a simulator |

### ⚡ [MaxMicro](maxmicro/README.en.md)

<img src="maxmicro/ch32v203/docs/caras.png" alt="Both sides of the MaxMicro D, with the charger underneath" width="65%">

Made for **portable nodes**: same size and same pins, with a charger of up to 2 A on the bottom side.

- They have parts on both sides and stick out 1 to 1.5 mm underneath.
- At 2 A they need a battery of 2000 mAh or more and a 3 A USB charger.
- They do not measure battery temperature: do not charge it at 0 °C or below.
- The MaxMicro D has an oscillator for USB, which needs [its own DAPLink build](maxmicro/ch32v203/README.en.md#the-usb-oscillator).

### 📻 Rev G: radio included

<img src="e80-lr2021/docs/caras.png" alt="Both sides of rev G, with the LR2021 module underneath" width="65%">

Rev D with an **Ebyte E80 (LR2021)** module soldered underneath: 868/915 MHz and 2.4 GHz, with one IPEX connector per band. Instead of holes it has [pads for soldering wires](e80-lr2021/README.en.md#pads-usb-at-the-top-component-side). You buy the E80 separately, and how it switches the antenna is still to be confirmed: read [what to check before ordering](e80-lr2021/README.en.md#check-before-ordering).

<details>
<summary><b>D or C.2? The USB chip</b></summary>
<br>

<img src="docs/variantes.png" alt="The two variants, CH32V203 and STM32C071" width="100%">

The nRF54L15 has no USB. A second chip acts as programmer and serial port:

| | ⭐ **D**: CH32V203 | **C.2**: STM32C071 |
|---|---|---|
| USB chip firmware | **Already exists**: [DAPLink](https://github.com/XIVN1987/DAPLink) | [Our own](stm32c071/firmware/README.en.md), tested only in a simulator |
| Chip price¹ | **$0.72** | $2.91 |
| On battery | **Off and isolated from the nRF** | Its firmware shuts it down |
| Battery reading | Divider on the carrier board | Divider on the carrier board or its own |
| First flash | With the `BOOT` jumper | Straight over USB |

¹ Unit price at JLCPCB on 25/12/2026.

</details>

<details>
<summary><b>E or F? Module or bare chip</b></summary>
<br>

<img src="nrf54lm20a-chip/docs/caras.png" alt="Both sides of rev F, with the bare nRF54LM20A" width="65%">

| | **E**: with module | **F**: bare chip |
|---|---|---|
| What it has | Minew ME54BS13 | nRF54LM20A-QGAA, ceramic antenna or IPEX |
| Bluetooth radio | The module's own | **Not tuned**: it has to be measured |
| Size | The antenna sticks out 4.2 mm | 18 × 33 mm |
| Where to buy | Minew; out of stock at LCSC | DigiKey, Farnell or TME; not at LCSC |

Their firmware relies on nRF54LM20A support that is not merged into Meshtastic yet, and the first flash needs an external SWD probe.

</details>

## 📌 Pinout

<img src="ch32v203/docs/pinout.en.png" alt="Rev D pinout" width="100%">

The coloured box is the name on the Pro Micro nRF52840 (`006` = P0.06, `104` = P1.04). Below it is the actual nRF54L15 pin. The functions are those of Meshtastic's `nrf52_promicro_diy_tcxo` variant, the one used by [fakeTec](https://github.com/sqtactical/FakeTec_2.4G) boards.

On the outside they are all the same except [rev G](e80-lr2021/README.en.md). Some internal pins differ, so **each board needs its own build**. No signal pin accepts 5 V.

<details>
<summary><b>Differences from a Pro Micro nRF52840</b></summary>

- The 3 middle pads (101, 102 and 107) are missing. This affects the E‑ink display and the encoder on some boards.
- VCC is always on. On the original you can switch it off with P0.13.

</details>

<details>
<summary><b>Internal pins that differ between D and C.2</b></summary>

| Signal | D | C.2 |
|---|---|---|
| Battery (pin 031) | P1.13 / AIN6 | P1.14 / AIN7 |
| BUSY (pin 029) | P1.12 | P1.13 |
| Console, nRF TX | P1.04 | P1.12 |
| Console, nRF RX | P1.14 | P1.11 |

Those of rev E and F are in their own READMEs.

</details>

## 🏭 Build it

Every board and every version has its own `fabricacion/` folder:

| File | What it is for |
|---|---|
| `gerbers.zip` | The board: 1.6 mm and 4 layers, or 2 on the `-2L` ones and the C.2-ECO |
| `BOM.csv` and `CPL.csv` | Assembly, with LCSC part numbers |
| `esquema.pdf` | The schematic, without KiCad |

Before you order:

1. **Get the module or main chip.**
   - D, C.2 and G: reserve the E73 at JLCPCB with "Pre-order". The E80 for rev G is bought separately.
   - D-ECO and C.2-ECO: buy the E73 separately and [solder it yourself](ch32v203-economica/README.en.md#soldering-the-module). It is not in the BOM.
   - E and F: buy the Minew module or the nRF54LM20A separately and send it to the assembler.
2. **Check stock** for the rest of the BOM, and the rotations in the assembly preview.
3. **Print the board at 1:1 scale** and compare it with your module and your Pro Micro.
4. **Try the USB connector on a sample**: its drawing recommends a 0.8 mm board and this one is 1.6 mm. The low-cost boards do not need this: they use another connector.

For rev F, read the [warning about the radio](nrf54lm20a-chip/README.en.md) first. For EasyEDA Pro, import `easyeda/importar-en-easyeda.zip`; the `-2L` versions and the low-cost boards do not include it.

## 💾 Flash it

| Boards | First time | Afterwards |
|---|---|---|
| D, D-ECO, G and MaxMicro D | Over USB: first the CH32V203 chip, then the nRF ([steps](ch32v203/README.en.md#programming)) | Serial port or Bluetooth |
| C.2, C.2-ECO and MaxMicro C.2 | Over USB: first [the STM32](stm32c071/firmware/README.en.md#flash-it), then the nRF | Serial port or Bluetooth |
| E, F and their MaxMicro | With an external SWD probe ([steps](firmware/README.en.md#nrf54lm20a-rev-e-and-f)) | USB |

The firmware is in [`firmware/`](firmware/README.en.md): Meshtastic, Jentastic and the bootloader. Binaries for other nRF54L15 boards will not work.

## 🚧 Status

**Done, not tested on a real board:** all schematics, boards and manufacturing files. The Meshtastic and Jentastic firmware builds for all of them. The STM32C071 firmware and the MaxMicro D's DAPLink pass their tests in a simulator.

**Still to do:**

- [ ] Build and test the first board, and the firmware on it
- [ ] Fix the [known faults](VERSIONS.en.md#changes)
- [ ] Confirm the assembly rotations of the low-cost boards at JLCPCB
- [ ] Measure charging, heat and noise on the MaxMicro
- [ ] Confirm the E80 antenna switch on rev G
- [ ] Tune the rev F radio with an analyser
- [ ] Port OxiMesh ([plan, in Spanish](firmware/oximesh-plan.md))

Building one, or found a fault? [Open an issue](https://github.com/sqtactical/PM-nRF54L15/issues) with the full name of the board.

<details>
<summary><b>How it works inside</b></summary>

Rev D, C.2 and G. On E and F, USB goes straight to the nRF54LM20A. The radio sits on the carrier board, except on rev G.

```mermaid
flowchart LR
    USB[USB-C] --> CHIP["USB chip<br>CH32V203 or STM32C071"]
    CHIP -- SWD --> NRF[nRF54L15]
    CHIP -- Serial --> NRF
    USB --> CHG[Charger] --> BAT[(LiPo)]
    USB --> REG[3.3 V regulator]
    BAT --> REG --> NRF
    NRF -- SPI --> RADIO[LoRa radio]
    NRF --> GPS[GPS, I2C and button]
```

</details>

<details>
<summary><b>Repository folders</b></summary>

```text
ch32v203/            Rev D
stm32c071/           Rev C.2
nrf54lm20a/          Rev E
nrf54lm20a-chip/     Rev F
e80-lr2021/          Rev G
*-sin-cargador/      The -NC boards (no charger)
*-economica/         The -ECO boards (low cost)
maxmicro/            The MaxMicro boards
  ├─ ch32v203/       MaxMicro D
  ├─ stm32c071/      MaxMicro C.2
  ├─ nrf54lm20a/     MaxMicro E
  └─ nrf54lm20a-chip/  MaxMicro F

Inside each board:
  ├─ hardware/       KiCad 10 project
  ├─ fabricacion/    Gerbers, BOM, CPL and schematic PDF
  ├─ 5v/             The -5V version
  ├─ 2capas/         The -2L version, where there is one
  ├─ easyeda/        File to import into EasyEDA Pro
  ├─ docs/           Images
  └─ tools/          Scripts that generate the schematic and board
firmware/            Meshtastic, Jentastic and bootloader
```

</details>

## 📄 License

Copyright © 2026 sqtactical. This design is released under the [CERN-OHL-S-2.0](LICENSE) license. The patches in `firmware/` follow [each project's license](firmware/README.en.md#license).

You may use, build, modify and sell it. If you distribute boards or a modified version, you must publish the complete design under the same license and keep these notices. It comes with **no warranty of any kind**.

Design source: <https://github.com/sqtactical/PM-nRF54L15>

<sub>The images use simplified models of some parts. Black is only a suggestion. Independent project, not affiliated with Meshtastic, Nordic, Ebyte or Minew.</sub>
