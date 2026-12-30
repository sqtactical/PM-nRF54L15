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
| To replace a Pro Micro nRF52840 with no fuss | ⭐ [**Rev D**](rev-D/D/README.en.md) |
| To charge a large battery faster, at up to 2 A | [**MaxMicro D**](maxmicro/MaxMicro-D/README.en.md) |
| Cheap JLCPCB assembly, soldering the module myself | [**Rev D-ECO**](rev-D/D-ECO/README.en.md), [**C.2-ECO**](rev-C.2/C.2-ECO/README.en.md) or [**E-ECO**](rev-E/E-ECO/README.en.md) |
| A complete node, with the LoRa radio included | [**Rev G**](rev-G/G/README.en.md). It does not plug into a Pro Micro socket |
| Native USB, with no second chip | [**Rev E**](rev-E/E/README.en.md), with a module, or [**rev F**](rev-F/F/README.en.md), with the bare chip |

**If in doubt, rev D.** There is one folder per revision, plus one for the MaxMicro boards. Inside each, there is one folder per board:

| Revision | Micro | USB | Boards inside |
|---|---|---|---|
| ⭐ [**Rev D**](rev-D/README.en.md) | nRF54L15, Ebyte E73 module | CH32V203 | [D](rev-D/D/README.en.md) · [D-5V](rev-D/D-5V/README.en.md) · [D-NC](rev-D/D-NC/README.en.md) · [D-NC-2L](rev-D/D-NC-2L/README.en.md) · [D-NC-5V](rev-D/D-NC-5V/README.en.md) · [D-ECO](rev-D/D-ECO/README.en.md) · [D-ECO-2L](rev-D/D-ECO-2L/README.en.md) · [D-ECO-LM](rev-D/D-ECO-LM/README.en.md) · [D-ECO-LM-2L](rev-D/D-ECO-LM-2L/README.en.md) |
| [**Rev C.2**](rev-C.2/README.en.md) | nRF54L15, Ebyte E73 module | STM32C071 | [C.2](rev-C.2/C.2/README.en.md) · [C.2-2L](rev-C.2/C.2-2L/README.en.md) · [C.2-5V](rev-C.2/C.2-5V/README.en.md) · [C.2-NC](rev-C.2/C.2-NC/README.en.md) · [C.2-NC-2L](rev-C.2/C.2-NC-2L/README.en.md) · [C.2-NC-5V](rev-C.2/C.2-NC-5V/README.en.md) · [C.2-ECO](rev-C.2/C.2-ECO/README.en.md) · [C.2-ECO-LM](rev-C.2/C.2-ECO-LM/README.en.md) |
| [**Rev E**](rev-E/README.en.md) | nRF54LM20A, Minew module | Native | [E](rev-E/E/README.en.md) · [E-2L](rev-E/E-2L/README.en.md) · [E-5V](rev-E/E-5V/README.en.md) · [E-NC](rev-E/E-NC/README.en.md) · [E-NC-2L](rev-E/E-NC-2L/README.en.md) · [E-NC-5V](rev-E/E-NC-5V/README.en.md) · [E-ECO](rev-E/E-ECO/README.en.md) |
| [**Rev F**](rev-F/README.en.md) | nRF54LM20A, bare chip | Native | [F](rev-F/F/README.en.md) · [F-5V](rev-F/F-5V/README.en.md) · [F-NC](rev-F/F-NC/README.en.md) · [F-NC-5V](rev-F/F-NC-5V/README.en.md) |
| [**Rev G**](rev-G/README.en.md) | nRF54L15, Ebyte E73 module, and LR2021 radio | CH32V203 | [G](rev-G/G/README.en.md) |
| ⚡ [**MaxMicro**](maxmicro/README.en.md), charging at up to 2 A | That of its letter | That of its letter | [MaxMicro-D](maxmicro/MaxMicro-D/README.en.md) · [MaxMicro-D-5V](maxmicro/MaxMicro-D-5V/README.en.md) · [MaxMicro-C.2](maxmicro/MaxMicro-C.2/README.en.md) · [MaxMicro-C.2-5V](maxmicro/MaxMicro-C.2-5V/README.en.md) · [MaxMicro-E](maxmicro/MaxMicro-E/README.en.md) · [MaxMicro-E-5V](maxmicro/MaxMicro-E-5V/README.en.md) · [MaxMicro-F](maxmicro/MaxMicro-F/README.en.md) · [MaxMicro-F-5V](maxmicro/MaxMicro-F-5V/README.en.md) |

Each folder has the name of its board, the same one written on the bottom side. On the MaxMicro boards, the letter is next to the version. Inside each group there is a table with the charging, layers and parts of each one.

You set the charging current with a solder jumper; if you leave it alone, you get the lowest one. Check how much your battery accepts.

### 🔖 How to read the names

The letter is the revision: which chips it has. The rest says what changes from the normal one. Within a revision, they all share pins and firmware.

| In the name | What changes | In which revisions |
|---|---|---|
| *(nothing)* | RAW is the battery, as on the Pro Micro nRF52840. **If in doubt, this one** | All. On rev G, RAW outputs 5 V |
| **`-5V`** | RAW outputs about 4.7 V when USB is connected. Does not replace a Pro Micro | C.2, D, E and F |
| **`-NC`** | No charger: USB does not charge the battery | C.2, D, E and F |
| **`-ECO`** | Cheap JLCPCB assembly. You solder the module yourself | C.2, D and E |
| **`-LM`** | An LM66200 chooses between USB and battery, instead of two diodes: uses more of the battery | C.2-ECO and D-ECO |
| **`-2L`** | 2 layers instead of 4: cheaper, and experimental. [Read this first](VERSIONS.en.md#2-layer-versions) | C.2, D and E |
| **`MaxMicro`** | Charger of up to 2 A underneath | C.2, D, E and F, in [their own folder](maxmicro/README.en.md) |

### 💶 Low cost: D-ECO, C.2-ECO and E-ECO

<img src="rev-D/D-ECO/docs/caras.png" alt="Both sides of the D-ECO, with the USB connector sitting on top" width="65%">

D, C.2 and E adapted to JLCPCB's economic assembly. Same pins and same firmware.

- **You solder the nRF module yourself**, with hot air or a hot plate: its contacts are underneath.
- Assembly has fixed costs of about $19 to $25 per order, against about $64 for the normal ones. Parts, board and shipping are not included.
- The USB connector sits on top, so they are taller on that side.

| | [**D-ECO**](rev-D/D-ECO/README.en.md) | [**C.2-ECO**](rev-C.2/C.2-ECO/README.en.md) | [**E-ECO**](rev-E/E-ECO/README.en.md) |
|---|---|---|---|
| nRF module | Ebyte E73 | Ebyte E73 | Minew ME54BS13 |
| Layers | 4, or [2 on the `-2L`](rev-D/D-ECO-2L/README.en.md) | 2 | 2 |
| Parts with a surcharge at JLCPCB | 5 | 4 | 3 |
| USB chip firmware | DAPLink, already exists | Our own, tested only in a simulator | None: native USB at 480 Mbit/s. **It may fail on 2 layers** |
| First flash | Over USB | Over USB | With an external SWD probe |

### ⚡ [MaxMicro](maxmicro/README.en.md)

<img src="maxmicro/MaxMicro-D/docs/caras.png" alt="Both sides of the MaxMicro D, with the charger underneath" width="65%">

Made for **portable nodes**: same size and same pins, with a charger of up to 2 A on the bottom side.

- They have parts on both sides and stick out 1 to 1.5 mm underneath.
- At 2 A they need a battery of 2000 mAh or more and a 3 A USB charger.
- They do not measure battery temperature: do not charge it at 0 °C or below.
- The MaxMicro D has an oscillator for USB, which needs [its own DAPLink build](maxmicro/MaxMicro-D/README.en.md#the-usb-oscillator).

### 📻 Rev G: radio included

<img src="rev-G/G/docs/caras.png" alt="Both sides of rev G, with the LR2021 module underneath" width="65%">

Rev D with an **Ebyte E80 (LR2021)** module soldered underneath: 868/915 MHz and 2.4 GHz, with one IPEX connector per band. Instead of holes it has [pads for soldering wires](rev-G/G/README.en.md#pads-usb-at-the-top-component-side). You buy the E80 separately, and how it switches the antenna is still to be confirmed: read [what to check before ordering](rev-G/G/README.en.md#check-before-ordering).

<details>
<summary><b>D or C.2? The USB chip</b></summary>
<br>

<img src="docs/variantes.png" alt="The two variants, CH32V203 and STM32C071" width="100%">

The nRF54L15 has no USB. A second chip acts as programmer and serial port:

| | ⭐ **D**: CH32V203 | **C.2**: STM32C071 |
|---|---|---|
| USB chip firmware | **Already exists**: [DAPLink](https://github.com/XIVN1987/DAPLink) | [Our own](rev-C.2/C.2/firmware/README.en.md), tested only in a simulator |
| Chip price¹ | **$0.72** | $2.91 |
| On battery | **Off and isolated from the nRF** | Its firmware shuts it down |
| Battery reading | Divider on the carrier board | Divider on the carrier board or its own |
| First flash | With the `BOOT` jumper | Straight over USB |

¹ Unit price at JLCPCB on 25/12/2026.

</details>

<details>
<summary><b>E or F? Module or bare chip</b></summary>
<br>

<img src="rev-F/F/docs/caras.png" alt="Both sides of rev F, with the bare nRF54LM20A" width="65%">

| | **E**: with module | **F**: bare chip |
|---|---|---|
| What it has | Minew ME54BS13 | nRF54LM20A-QGAA, ceramic antenna or IPEX |
| Bluetooth radio | The module's own | **Not tuned**: it has to be measured |
| Size | The antenna sticks out 4.2 mm | 18 × 33 mm |
| Where to buy | Minew; out of stock at LCSC | DigiKey, Farnell or TME; not at LCSC |

Their firmware relies on nRF54LM20A support that is not merged into Meshtastic yet, and the first flash needs an external SWD probe.

</details>

## 📌 Pinout

<img src="rev-D/D/docs/pinout.en.png" alt="Rev D pinout" width="100%">

The coloured box is the name on the Pro Micro nRF52840 (`006` = P0.06, `104` = P1.04). Below it is the actual nRF54L15 pin. The functions are those of Meshtastic's `nrf52_promicro_diy_tcxo` variant, the one used by [fakeTec](https://github.com/sqtactical/FakeTec_2.4G) boards.

On the outside they are all the same except [rev G](rev-G/G/README.en.md). Some internal pins differ, so **each board needs its own build**. No signal pin accepts 5 V.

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
| `gerbers.zip` | The board: 1.6 mm and 4 layers, or 2 on the `-2L` ones, the C.2-ECO, the C.2-ECO-LM and the E-ECO |
| `BOM.csv` and `CPL.csv` | Assembly, with LCSC part numbers |
| `esquema.pdf` | The schematic, without KiCad |

Before you order:

1. **Get the module or main chip.**
   - D, C.2 and G: reserve the E73 at JLCPCB with "Pre-order". The E80 for rev G is bought separately.
   - D-ECO and C.2-ECO: buy the E73 separately and [solder it yourself](rev-D/D-ECO/README.en.md#soldering-the-module). It is not in the BOM.
   - E-ECO: the same, with the [Minew module](rev-E/E-ECO/README.en.md#soldering-the-module).
   - E and F: buy the Minew module or the nRF54LM20A separately and send it to the assembler.
2. **Check stock** for the rest of the BOM, and the rotations in the assembly preview.
3. **Print the board at 1:1 scale** and compare it with your module and your Pro Micro.
4. **Try the USB connector on a sample**: its drawing recommends a 0.8 mm board and this one is 1.6 mm. The low-cost boards do not need this: they use another connector.

For rev F, read the [warning about the radio](rev-F/F/README.en.md) first. For EasyEDA Pro, open the native project, `easyeda/PM-nRF54-….epro2`. The `-LM` boards and the E-ECO only include the zip to import. [What to keep in mind](rev-D/D/README.en.md#easyeda).

## 💾 Flash it

| Boards | First time | Afterwards |
|---|---|---|
| D, D-ECO, G and MaxMicro D | Over USB: first the CH32V203 chip, then the nRF ([steps](rev-D/D/README.en.md#programming)) | Serial port or Bluetooth |
| C.2, C.2-ECO and MaxMicro C.2 | Over USB: first [the STM32](rev-C.2/C.2/firmware/README.en.md#flash-it), then the nRF | Serial port or Bluetooth |
| E, E-ECO, F and their MaxMicro | With an external SWD probe ([steps](firmware/README.en.md#nrf54lm20a-rev-e-and-f)) | USB |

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
rev-C.2/             nRF54L15 and STM32C071
rev-D/               nRF54L15 and CH32V203
  ├─ D/              The normal one
  ├─ D-NC/           No charger
  ├─ D-ECO-2L/       And so on: the folder is the name of the board
  └─ …
rev-E/               nRF54LM20A in a module
rev-F/               bare nRF54LM20A
rev-G/               nRF54L15 with LR2021 radio
maxmicro/            The MaxMicro boards of revisions C.2, D, E and F
firmware/            Meshtastic, Jentastic and bootloader
tools/               Script that regenerates the -5V versions

Inside each board:
  ├─ hardware/       KiCad 10 project
  ├─ fabricacion/    Gerbers, BOM, CPL and schematic PDF
  ├─ easyeda/        EasyEDA Pro project (.epro2)
  ├─ docs/           Images
  └─ tools/          Scripts that generate the schematic and board
                     (the -5V and -2L ones use those of their normal board)
```

</details>

## 📄 License

Copyright © 2026 sqtactical. This design is released under the [CERN-OHL-S-2.0](LICENSE) license. The patches in `firmware/` follow [each project's license](firmware/README.en.md#license).

You may use, build, modify and sell it. If you distribute boards or a modified version, you must publish the complete design under the same license and keep these notices. It comes with **no warranty of any kind**.

Design source: <https://github.com/sqtactical/PM-nRF54L15>

<sub>The images use simplified models of some parts. Black is only a suggestion. Independent project, not affiliated with Meshtastic, Nordic, Ebyte or Minew.</sub>
