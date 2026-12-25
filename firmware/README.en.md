[← Back to start](../README.en.md) · [🇪🇸 Español](README.md)

# Firmware for PM-nRF54L15

> [!WARNING]
> Meshtastic and Jentastic **build, but have not been tested on any board**.

| Firmware | Patch | Applies to | Flash used |
|---|---|---|---|
| [Meshtastic](https://github.com/meshtastic/firmware) 2.8.4 | [meshtastic.patch](meshtastic.patch) | `develop`, commit `566e23b` | 53% |
| [Jentastic](https://github.com/derpyspike/jentastic) 2.8.303 | [jentastic.patch](jentastic.patch) | `main`, commit `e3c95dc` | 71% |
| [Bootloader](https://github.com/meshtastic/nRF54_Bootloader) | [nrf54_bootloader.patch](nrf54_bootloader.patch) | tag `v0.3.0` | 78% |
| [OxiMesh](https://github.com/derpyspike/oximesh) | [Plan only, in Spanish](oximesh-plan.md) | `main`, commit `bc55ac6` | |

Each board needs its own build, because the console, BUSY and battery pins differ. The versions without a battery charger use the same build as their original:

| Board | PlatformIO environment |
|---|---|
| CH32V203 | `promicro_nrf54l15_ch32v203` |
| STM32C071 | `promicro_nrf54l15_stm32c071` |

## Build

With git and [PlatformIO](https://platformio.org/), from a folder with a short path, replacing the patch path with yours:

```sh
git clone --branch develop --recurse-submodules https://github.com/meshtastic/firmware.git
cd firmware
git checkout 566e23b
git submodule update --init --recursive
git apply path/to/meshtastic.patch
pio run -e promicro_nrf54l15_ch32v203
```

The `firmware-….hex` in `.pio/build/<environment>/` contains the bootloader, the SoftDevice and the firmware. Flash it over SWD on a blank module.

For Jentastic, change the repository, branch, commit and patch.

> [!IMPORTANT]
> Do not use the bootloader PlatformIO ships by default. Its DFU button is on P1.13, which is BUSY or the battery here, and it could leave the board stuck in DFU mode. The patches already replace it with one made for each board.

## What it includes

- The pins and radios of `nrf52_promicro_diy_tcxo`: SX1262, SX1268, LLCC68, RF95, LR1121 and LR2021, detected at boot.
- GPS on its own serial port, so the USB console and pins 006/008 keep theirs.
- In Jentastic, also the reset reason, chip identification and `FS` command adapted to the nRF54L15.

## Known limits

- It uses the 32 kHz RC oscillator, like the original Pro Micro. It draws slightly more than a crystal.
- The button is polled: the Arduino core only has interrupts on port P1.
- On the CH32V203, the battery is read on pin 031 and needs the divider on the carrier board.
- Jentastic's "Oxi Backup" is not available on the nRF54L15.
- The STM32C071 firmware does not exist yet. Without it, that board has no USB console and is flashed with an external SWD probe.

## What to test first

1. Boot, LED and serial console.
2. Radio detection and a message with another node.
3. Bluetooth and pairing.
4. GPS and battery reading.
5. Shutdown, wake-up with the button and entering DFU mode.

## License

The patches modify other people's projects and follow **each project's own license**, not the board's CERN-OHL-S: Meshtastic, GPL-3.0; Jentastic, AGPL-3.0; bootloader, MIT. The first two include the compiled bootloader.
