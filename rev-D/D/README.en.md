[← Rev D](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# PM-nRF54L15 · CH32V203 variant (rev D)

![Both sides of the board](docs/caras.png)

> [!IMPORTANT]
> **Version 2.0.** RAW is the battery, wired to B+, as on the original Pro Micro. If you need a 5 V output there, build the [`-5V` version](../D-5V/README.en.md). On v1.0 boards (no number on the silkscreen) **never connect a battery to RAW**: [why](../../VERSIONS.en.md).

18 × 33 mm board (38.2 mm with the 54LP antenna), 4 layers, pin rows 15.24 mm apart. The pins follow the order of the **Pro Micro nRF52840** (nice!nano, SuperMini) and the functions of Meshtastic's `nrf52_promicro_diy_tcxo` variant, the one used by fakeTec boards.

- **Module**: E73-2G4M54LP(15) (PCB antenna) or E73-2G4M08S1FX (IPEX connector). Same 40 pads.
- **USB**: CH32V203G6U6. The nRF54L15 has no USB; this chip acts as serial port and SWD programmer (CMSIS-DAP).
- **Sunken USB-C**, module on the opposite edge and no components on the bottom side.
- **Status**: designed and checked with ERC/DRC. **Not built or tested.** The [firmware](../../firmware/README.en.md) builds, also untested.

## Pinout (USB at the top, component side)

![Pinout](docs/pinout.en.png)

The number is the one printed on the Pro Micro nRF52840 (`006` = P0.06, `104` = P1.04).

| Left | Function | nRF54L15 | | Right | Function | nRF54L15 |
|---|---|---|---|---|---|---|
| 006 | Serial2 RX | P1.05 | | RAW | Battery +, same as B+ | |
| 008 | Serial2 TX | P1.06 | | GND | | |
| GND | | | | RST | Reset | nRESET |
| GND | | | | VCC | **3.3 V** | |
| 017 | RXEN | P2.03 | | 031 | Battery (ADC) | P1.13 (AIN6) |
| 020 | GPS TX (MCU output) | P1.07 | | 029 | BUSY | P1.12 |
| 022 | GPS RX (MCU input) | P1.08 | | 002 | MISO | P2.04 |
| 024 | GPS EN | P2.08 | | 115 | MOSI | P2.02 |
| 100 | Button | P0.01 | | 113 | CS | P1.10 |
| 011 | SCL | P0.04 | | 111 | SCK | P2.01 |
| 104 | SDA | P0.03 | | 010 | DIO1 | P1.09 |
| 106 | Free | P0.00 | | 009 | Radio reset | P2.07 |

Internal: LED on P2.00 (active high), console and DFU to the CH32 on P1.04 (nRF TX) and P1.14 (nRF RX).

## Differences from the Pro Micro nRF52840

- **The 3 centre pads are missing** (101, 102, 107): the module takes that space. This affects the E-ink display and the encoder on some fakeTec boards.
- **VCC is always on.** On the original it can be switched off with P0.13.
- **RXEN, GPS EN and radio reset** are on port P2, which cannot generate interrupts. They are outputs, so this has no effect.
- **The board does not measure the battery itself.** It uses the carrier board's divider on pin 031, as Meshtastic expects. Without that divider there is no reading.
- **RAW is the battery** (4.2 V at most): never feed 5 V into it. Logic is 3.3 V; no pin is 5 V tolerant.

## Meshtastic firmware

This board has its own Meshtastic and Jentastic variant, `promicro_nrf54l15_ch32v203`. It builds, but it is **untested**. The patches and steps are in [firmware](../../firmware/README.en.md).

Binaries for other nRF54L15 boards, such as the XIAO, **will not work**: the radio, console and I2C pins differ.

## Programming

**1. CH32V203 (once only).** Close the `BOOT` jumper (bottom side), plug in USB and flash `DAPLink.bin` from [XIVN1987/DAPLink](https://github.com/XIVN1987/DAPLink) (`CH32V203` folder) with WCHISPTool. Open the jumper and plug it in again.

**2. nRF54L15, first time.** Once the CH32 is flashed, over the same USB port with pyOCD:

```powershell
pyocd load -t nrf54l --erase chip firmware.hex
```

`firmware.hex` is the file produced by the [build](../../firmware/README.en.md#build) and includes everything. pyOCD has an open issue about loading on the nRF54L ([#1985](https://github.com/pyocd/pyOCD/issues/1985)): if it fails, use an external probe on the `DIO` and `CLK` pads.

**3. Updates.** Over serial (DFU) or Bluetooth, with the [Meshtastic bootloader](https://github.com/meshtastic/nRF54_Bootloader).

The CH32 is powered from USB only. On battery it stays off, and U6 and Q1 isolate it from the nRF.

## Power

- Single-cell LiPo on **B+** (above RAW) and **B-** (above 006). **No reverse polarity protection**: use protected batteries.
- **Charges at 100 mA** by default. Closing the `470mA` jumper (JP1, bottom side) raises it to about 470 mA, only for batteries of 500 mAh or more and with a USB port rated for 1 A or more. If the charger gets hot, it lowers the current by itself.
- RAW and B+ are the same point: connect the battery to either one. It charges from USB only.

## Manufacturing

- `fabricacion/gerbers.zip`: 4 layers, 1.6 mm, minimum track/clearance 0.15/0.13 mm, vias 0.3/0.5 mm.
- `fabricacion/BOM.csv` and `fabricacion/CPL.csv`: top-side assembly only, Standard service. Check rotations in the preview.
- Inner layer 2 carries the 3.3 V plane and a few tracks.
- The E73-2G4M08S1FX module (C54582385) has to be ordered in advance with "Pre-order" at JLCPCB. They do not carry the 54LP(15).

## Check before ordering

1. Print at 1:1 scale and overlay a Pro Micro nRF52840 and the actual module.
2. **USB connector** (C2906290): its drawing recommends a 0.8 mm board; 1.6 mm is used here so it sits flush. Order a sample before a full run.
3. Make sure the manufacturer accepts plated slots 0.6 mm wide.

## Regenerate

```powershell
powershell -ExecutionPolicy Bypass -File tools\build_sch.ps1
powershell -ExecutionPolicy Bypass -File tools\build_pcb.ps1
powershell -ExecutionPolicy Bypass -File tools\export.ps1
```

`build_pcb.ps1` deletes and rebuilds the `.kicad_pcb`: do not run it if you have edited the board by hand. To rebuild the board with the tracks already saved in `tools/route_out.json`, run `tools\build_sch.ps1` and then `tools\check.ps1`.

## EasyEDA

**The easiest way:** open [`easyeda/PM-nRF54-D.epro2`](easyeda/PM-nRF54-D.epro2), the native project, in EasyEDA Pro. It already has the LCSC part numbers and full-size silkscreen text. Every board except the `-LM` ones and the E-ECO has its own in its `easyeda/` folder.

EasyEDA's DRC reports the following:

- **All boards:** "Import Changes" between schematic and board. Do not import those changes: the connections already match KiCad.
- **C.2-ECO:** two extra ground vias with "No Connection". The rest of the ground is connected.
- **MaxMicro:** four spacing warnings, caused by the outline of bottom-side parts next to the pins. On the MaxMicro-C.2 they are D2 and C21, with 0.32 mm or more between pads.

On the F boards, C19 and R14 are not fitted and stay out of the BOM, even though the schematic shows an LCSC part number for them.

To manufacture, use the gerbers in `fabricacion/`, which come from KiCad.

You can also import the KiCad project. EasyEDA cannot read KiCad 10 files, so use `easyeda/importar-en-easyeda.zip` (KiCad 9 format) and check that the LCSC part numbers match `fabricacion/BOM.csv`. EasyEDA drops some of them on import. It also draws silkscreen text smaller: increase its size by 30%.
