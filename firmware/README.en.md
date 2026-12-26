[← Back to start](../README.en.md) · [🇪🇸 Español](README.md)

# Firmware for PM-nRF54L15

> [!WARNING]
> Meshtastic and Jentastic **build, but have not been tested on any board**.

| Firmware | Patch | Applies to | Flash, nRF54L15 | Flash, nRF54LM20A |
|---|---|---|---|---|
| [Meshtastic](https://github.com/meshtastic/firmware) 2.8.4 | [meshtastic.patch](meshtastic.patch) | `develop`, commit `566e23b` | 53% | 41% |
| [Jentastic](https://github.com/derpyspike/jentastic) 2.8.303 | [jentastic.patch](jentastic.patch) | `main`, commit `e3c95dc` | 71% | 55% |
| [Bootloader](https://github.com/meshtastic/nRF54_Bootloader) | [nrf54_bootloader.patch](nrf54_bootloader.patch) | tag `v0.3.0` | 78% | |
| [nRF54LM20A bootloader](https://github.com/cvaldess/nRF54_Bootloader) | [nrf54lm20a_bootloader.patch](nrf54lm20a_bootloader.patch) | tag `v0.5.0-lm20dk.1` | | 61% |
| [OxiMesh](https://github.com/derpyspike/oximesh) | [Plan only, in Spanish](oximesh-plan.md) | `main`, commit `bc55ac6` | | |

Each board needs its own build, because the console, BUSY and battery pins differ. The versions without a battery charger and the MaxMicro ones use the same build as their base board:

| Board | Chip | PlatformIO environment |
|---|---|---|
| Rev D, CH32V203 | nRF54L15 | `promicro_nrf54l15_ch32v203` |
| Rev C.2, STM32C071 | nRF54L15 | `promicro_nrf54l15_stm32c071` |
| Rev G, node with E80 LR2021 | nRF54L15 | `promicro_nrf54l15_e80` |
| Rev E, Minew module | nRF54LM20A | `promicro_nrf54lm20a_module` |
| Rev F, bare chip | nRF54LM20A | `promicro_nrf54lm20a_chip` |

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

## nRF54LM20A: rev E and F

> [!WARNING]
> Support for this chip **is not merged into Meshtastic yet**. It relies on third-party branches under review ([#12130](https://github.com/meshtastic/firmware/pull/12130)), pinned to exact versions. Their author tested them on Nordic's board, not on these.

- **The first time**, flash `firmware-….hex` with an SWD probe. It contains everything.
- **After that, over USB**: hold the button (pin 100) while powering up and copy `firmware-….uf2` to the drive that appears, `PM54E-BOOT` or `PM54F-BOOT`. `pio run -t upload` and Bluetooth also work.
- **Do not mix the two builds**: rev E and rev F have different pins.
- **Console** over the chip's own USB. GPS and pins 006/008 each have their own serial port.
- **Crystals**: it uses both crystals on the board. On rev F, the firmware sets their internal capacitors to Nordic's values (15 and 17 pF per pin), which should be fine-tuned by measuring.
- **USB detection** reads a register that Nordic does not document, the same one Zephyr uses.

## What it includes

- The pins and radios of `nrf52_promicro_diy_tcxo`: SX1262, SX1268, LLCC68, RF95, LR1121 and LR2021, detected at boot. Rev G only has the LR2021.
- GPS on its own serial port, so the USB console and pins 006/008 keep theirs.
- In Jentastic, also the reset reason, chip identification and `FS` command adapted to both chips.

## Known limits

- On the nRF54L15 it uses the 32 kHz RC oscillator, like the original Pro Micro. It draws slightly more than a crystal.
- On the nRF54L15 the button is polled: the Arduino core only has interrupts on port P1.
- On the CH32V203, the battery is read on pin 031 and needs the divider on the carrier board.
- On rev G, the E80 antenna switch table comes from Jentastic and is unconfirmed: Ebyte's manual does not give one.
- Jentastic's "Oxi Backup" is not available on either chip.
- The [STM32C071 firmware](../rev-C.2/C.2/firmware/README.en.md), for that board's USB chip, is also untested on hardware.

## What to test first

1. Boot, LED and serial console.
2. Radio detection and a message with another node.
3. Bluetooth and pairing.
4. GPS and battery reading.
5. Shutdown, wake-up with the button and entering DFU mode.

## License

The patches modify other people's projects and follow **each project's own license**, not the board's CERN-OHL-S: Meshtastic, GPL-3.0; Jentastic, AGPL-3.0; bootloader, MIT. The first two include the compiled bootloader.
