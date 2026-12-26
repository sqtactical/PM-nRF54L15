# DAPLink with the Y1 oscillator

[Español](README.md)

[XIVN1987's DAPLink](https://github.com/XIVN1987/DAPLink) (commit `2614f93`) built so that the CH32V203 on the MaxMicro D uses its 8 MHz oscillator. **Only for that board and its `-5V` version**: the others have no Y1.

**Not tested on a real board.**

| File | What it is |
|---|---|
| `DAPLink-MaxMicro-D-Y1.bin` / `.hex` | What you flash to the CH32 with WCHISPTool |
| `reloj_y1.c` | Clock start-up: Y1 to 144 MHz, or the internal clock if Y1 does not respond |
| `interrupciones.S`, `gcc_estandar.h` | Replace the WCH compiler extensions |
| `compilar.ps1` | Builds everything without modifying DAPLink |
| `tools/simular.js` | Simulator to test start-up and USB |

## Building

With PlatformIO's RISC-V compiler (`toolchain-riscv32-esp`):

```powershell
git clone https://github.com/XIVN1987/DAPLink
powershell -ExecutionPolicy Bypass -File compilar.ps1 -DAPLink DAPLink
```

## What was checked in the simulator

```powershell
node tools\simular.js DAPLink-MaxMicro-D-Y1.bin hse
```

With Y1 working (`hse`), with Y1 taking 3 ms (`tarde`) and without Y1 (`nohse`):

- it starts at 144 MHz, with 48 MHz for USB;
- the computer identifies it as `XV-Link CMSIS-DAP` and it answers a CMSIS-DAP command;
- interrupts do not alter any register.

The simulator is our own and only imitates what this firmware uses. It does not check the serial port, SWD programming or the electrical behaviour of Y1.

## Licences

DAPLink is MIT ([licence](LICENSE-DAPLink.txt)). The WCH libraries it includes are Apache-2.0. Our files in this folder are MIT.
