[← Rev G](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# PM-nRF54L15 · node with LR2021 (rev G)

![Both sides of the board](docs/caras.png)

[Rev D](../../rev-D/D/README.en.md) turned into a complete LoRa node: the same nRF54L15 with CH32V203 and charger, plus an **Ebyte E80-900M2212S (LR2021)** module soldered underneath. 18 × 33 mm board, 4 layers.

- **No holes**: the pads on the top side are for soldering wires. **It does not plug into a Pro Micro carrier board.**
- **Radio**: LR2021, 868/915 MHz at 22 dBm and 2.4 GHz at 12 dBm. Each band has its own IPEX-1 connector, next to the USB port.
- **Bluetooth**: E73 module, same as rev D, with its antenna on the edge opposite the USB port.
- **Battery**: the board has its own divider to measure it.
- **Status**: designed and checked with ERC/DRC. **Not built or tested.** The [firmware](../../firmware/README.en.md) builds, also untested.

> [!CAUTION]
> Connect the antenna for the band you use **before powering up**. Transmitting without an antenna can damage the radio.

## Pads (USB at the top, component side)

![Pinout](docs/pinout.en.png)

| Left | Function | nRF54L15 | | Right | Function |
|---|---|---|---|---|---|
| B- | Battery, negative | | | B+ | Battery, positive |
| RX2 | Serial2 RX | P1.05 | | 5V | Output: about 4.7 V with USB, or the battery minus 0.35 V |
| TX2 | Serial2 TX | P1.06 | | GND | |
| GND | | | | RST | nRF reset |
| GND | | | | 3V3 | 3.3 V output |
| 470 | Jumper: 470 mA charging | | | GND | |
| GTX | GPS TX (out of the MCU) | P1.07 | | 3V3 | 3.3 V output |
| GRX | GPS RX (into the MCU) | P1.08 | | DIO | nRF SWDIO |
| GEN | GPS EN | P2.08 | | CLK | nRF SWCLK |
| BTN | Button, to GND | P0.01 | | BOOT | Jumper: flash the CH32 |
| SCL | I2C | P0.04 | | | |
| SDA | I2C | P0.03 | | | |
| IO | Free | P0.00 | | | |

The pads are 1.8 × 1.5 mm and keep the 2.54 mm pitch. 3.3 V logic: no pin tolerates 5 V, and the `5V` pad takes 5.5 V at most. **Do not connect the battery to `5V`**: it goes to B+. On v1.0 boards that pad reads `RAW` ([versions](../../VERSIONS.en.md)).

## Internal radio wiring

It uses the same nRF54L15 pins as rev D:

| E80 | Pad | nRF54L15 |
|---|---|---|
| MISO | 3 | P2.04 |
| MOSI | 4 | P2.02 |
| SCK | 5 | P2.01 |
| NSS | 6 | P1.10 |
| BUSY | 7 | P1.12 |
| NRESET | 21 | P2.07 |
| DIO9 (interrupt) | 22 | P1.09 |

The battery is read on P1.13, through a 1:2 divider. The other E80 DIOs and its two antenna pads are left unconnected.

## Firmware

Environment `promicro_nrf54l15_e80`, for Meshtastic and Jentastic. The steps are in [firmware](../../firmware/README.en.md). **Do not use the rev D one**: it sets up the radio and the battery differently.

The first flash is [the same as on rev D](../../rev-D/D/README.en.md#programming), with the `BOOT` jumper on the top side.

## Power

- Same as [rev D](../../rev-D/D/README.en.md#power): charges at 100 mA, or about 470 mA with the `470` jumper.
- The radio draws about 114 mA when transmitting at 915 MHz, according to Ebyte. The regulator supplies 500 mA for the whole board.

## Manufacturing

- `fabricacion/gerbers.zip`: 4 layers, 1.6 mm, minimum track/clearance 0.15/0.13 mm, via 0.3/0.5 mm.
- **Two-sided assembly**: only the E80 goes on the bottom. JLCPCB lists it as C55338904, but **out of stock** and with a minimum order of 441 (25 Dec 2026). For a few boards, order the assembly without the E80 (`U8`), buy the module separately and solder it yourself.
- The E80 has 9 ground pads underneath that a soldering iron cannot reach. Soldering them takes an oven, a hot plate or hot air. If you only solder the edges by hand, ground goes through its 8 GND pads.
- The E73 module has to be ordered beforehand with "Pre-order" at JLCPCB.
- Check the rotations in the preview, especially the E80.

## Check before ordering

1. **The E80's antenna switch.** Ebyte's manual does not mention one and public sources disagree. The firmware uses [Jentastic's table](https://github.com/derpyspike/jentastic/tree/main/variants/esp32s3/cutretech-esp32s3-e80-lr2021) for this module. If the radio transmits or receives poorly, start there.
2. **The E80 footprint.** It comes from the [drawing in the manual](https://www.cdebyte.com/products/E80-900M2212S%28LR2021%29/4), with the side pads trimmed to fit 18 mm. Print it at 1:1 and compare it with the module.
3. **Height.** The E80 sticks out about 3 mm underneath.
4. **USB connector**: same warnings as on [rev D](../../rev-D/D/README.en.md#check-before-ordering).
5. **The 2.4 GHz antennas**: Bluetooth and the E80 share the band. Keep them as far apart as you can.

## Regenerate

```powershell
powershell -ExecutionPolicy Bypass -File tools\build_sch.ps1
powershell -ExecutionPolicy Bypass -File tools\check.ps1
powershell -ExecutionPolicy Bypass -File tools\export.ps1
```

It uses the tracks saved in `tools/route_out.json` and rebuilds the `.kicad_pcb`: do not run it if you have edited the board by hand.

## EasyEDA

In EasyEDA Pro, open [`easyeda/PM-nRF54-G.epro2`](easyeda/PM-nRF54-G.epro2), the native project ([what to keep in mind](../../rev-D/D/README.en.md#easyeda)). You can also import `easyeda/importar-en-easyeda.zip` (KiCad 9 format) and check that the LCSC part numbers match `fabricacion/BOM.csv`.
