[← Back to the board](../README.en.md) · [🇪🇸 Español](README.md)

# USB chip firmware (STM32C071G8U6)

It turns the STM32 into a serial port and programmer for the nRF54L15. It works on [rev C.2](../README.en.md) and on [C.2-NC, without the charger](../../stm32c071-sin-cargador/README.en.md).

> [!WARNING]
> **It builds and passes its tests in a simulator, but it has not been tested on any board.**

## What it does

- **USB serial port** to the nRF console, from 733 baud to 3 Mbaud.
- **CMSIS-DAP v2 programmer** over SWD, for pyOCD, OpenOCD or probe-rs. Windows needs no drivers.
- **Puts the nRF in DFU mode with no buttons**: closing the port at 1200 baud sends the double reset its bootloader expects.
- **Powers down without USB** (Shutdown mode) and starts again when it is plugged in.

Opening or closing the console at any other speed does not reset the nRF.

## Flash it

The built file is [`release/pm-nrf54l15-usb-stm32c071.bin`](release/pm-nrf54l15-usb-stm32c071.bin).

1. Plug the board into USB. With empty memory, the STM32 boots into DFU by itself.
2. Flash it with STM32CubeProgrammer at address `0x08000000`, or with [dfu-util](https://dfu-util.sourceforge.net/):

```sh
dfu-util -a 0 -s 0x08000000:leave -D pm-nrf54l15-usb-stm32c071.bin
```

**To update it**, open and close the port at 1234 baud and it goes back to DFU. In PowerShell, with your port instead of `COM5`:

```powershell
$p = New-Object IO.Ports.SerialPort COM5,1234; $p.DtrEnable = $true; $p.Open(); $p.Close()
```

If something goes wrong, recover it over SWD with an external probe: `SD` is SWDIO, `BT` is SWCLK and `RS` is reset. Without USB the chip is off, so plug in USB or use "connect under reset".

## Use it

Flash the nRF for the first time:

```sh
pyocd load -t nrf54l --erase chip firmware.hex
```

To update it over serial, close the port at 1200 baud or use the `--touch 1200` option of `adafruit-nrfutil`.

## Build and test

With [PlatformIO](https://platformio.org/), from this folder. The tests need [Node.js](https://nodejs.org/) 18 or later:

```sh
pio run
node test/run.js .pio/build/usb/firmware.bin
```

`test/sim.js` runs the real binary on a simulated STM32C071, with a virtual PC and nRF54. It checks USB enumeration, the serial port under load, SWD reads and writes, resets, power-down and random commands. **It does not replace a board**: it does not simulate electrical signals, power draw or chip errata.

## What to check on the first board

1. Windows, Linux or macOS detect both devices.
2. Power draw on battery without USB, and wake-up when it is plugged in.
3. pyOCD reads and flashes the nRF54L15.
4. The jump to the STM32 DFU (1234 baud) works.
5. Updating the nRF at 1200 baud.

## Licenses

The code in `src/` and `test/` is MIT. `third_party/` keeps its own: TinyUSB, MIT; Arm CMSIS and CMSIS-DAP, Apache-2.0; ST headers, Apache-2.0.

The USB ID `1209:0001` is the [pid.codes](https://pid.codes/) test ID. If you hand out boards, request your own.
