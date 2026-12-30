[← Back to start](README.en.md) · [🇪🇸 Español](VERSIONES.md)

# Versions

## Do you have a v1.0 board?

**You do if its silkscreen only says `rev D`, `rev E`…, with no version number.**

> [!CAUTION]
> On v1.0, the RAW pin outputs about 4.7 V when USB is connected. On a Pro Micro nRF52840 that pin is the battery. If your carrier board wires the battery there, **v1.0 would overcharge it, with a risk of fire**.

You can still use a v1.0 board:

1. **Do not plug it into a carrier board that wires the battery to RAW**, unless you leave that pin unsoldered.
2. Connect the battery only to **B+ and B-**.

The same goes for rev G v1.0: its `RAW` pad is not for the battery.

## How to read the names

`MaxMicro D-5V v2.0`, `D-NC v2.0`, `C.2-NC-5V v2.0`…

| Part | Meaning |
|---|---|
| `MaxMicro` | Charger of up to 2 A underneath |
| `D`, `C.2`, `E`, `F`, `G` | The design: which chips it has |
| `-NC` | No battery charger |
| `-5V` | The RAW pin outputs 5 V. Without this, RAW is the battery |
| `-2L` | 2-layer board instead of 4 |
| `-ECO` | Made for JLCPCB's economic assembly. The [D-ECO](rev-D/D-ECO/README.en.md) has 4 layers, with a `-2L` version, and the [C.2-ECO](rev-C.2/C.2-ECO/README.en.md) and [E-ECO](rev-E/E-ECO/README.en.md) have 2 |
| `-LM` | Uses an LM66200 instead of two diodes to choose between USB and battery |
| `v2.0` | The version |

In the version, the **first number** goes up when the job of any pin changes: do not assume you can swap one for the other. The **second** goes up with fixes that leave the pins alone.

The full name is on the bottom side of every board. When you ask a question or report a fault, copy it exactly.

## Normal or `-5V`

| | Normal | `-5V` |
|---|---|---|
| The pin next to B+ | `RAW`, wired to B+ | `5V` |
| With USB | Battery voltage | About 4.7 V |
| On battery only | Battery voltage | Battery voltage minus about 0.35 V |
| Battery on that pin | Yes | **Never** |
| 5 V into that pin | **Never** | Yes, 5.5 V at most. It does not charge the battery |
| Replaces a Pro Micro nRF52840 | Yes | No |

Both have the same parts and the same firmware. Rev G only comes with the 5 V output, because B+ and B- are right next to it and it does not plug into a socket.

## 2-layer versions

Same parts, pins and firmware as the normal version, on a 2-layer board, which is cheaper to make. **Experimental: not built or tested.** There is no 2-layer `-5V`.

| Board | Keep in mind |
|---|---|
| [**D-NC-2L**](rev-D/D-NC-2L/README.en.md) | 12 Mbit/s USB: not very sensitive to routing |
| [**D-ECO-2L**](rev-D/D-ECO-2L/README.en.md) and [**D-ECO-LM-2L**](rev-D/D-ECO-LM-2L/README.en.md) | 12 Mbit/s USB: not very sensitive to routing |
| [**C.2-2L**](rev-C.2/C.2-2L/README.en.md) | 12 Mbit/s USB: not very sensitive to routing |
| [**C.2-NC-2L**](rev-C.2/C.2-NC-2L/README.en.md) | 12 Mbit/s USB: not very sensitive to routing |
| [**E-2L**](rev-E/E-2L/README.en.md) | 480 Mbit/s USB: **may fail** |
| [**E-NC-2L**](rev-E/E-NC-2L/README.en.md) | 480 Mbit/s USB: **may fail** |
| [**E-ECO**](rev-E/E-ECO/README.en.md) | 480 Mbit/s USB: **may fail**, although it has more ground underneath than the E-2L. Its parts are different |

Without the two inner layers, the tracks cut the ground plane into pieces. There may be more noise and slightly less radio range than with 4 layers. On rev E, the USB lines are also about 30 mm long and only half of that runs over ground. **If in doubt, build the 4-layer one.**

The normal D and G do not fit on 2 layers with their parts where they are. F and the MaxMicro boards were not attempted: they need the inner layers for the antenna or for the charging current.

## Changes

### E-ECO v1.0 (not built or tested)

New board: E on 2 layers, for economic assembly, with a USB connector that sits on top. Its RAW is the battery. Its v1.0 does **not** have the fault of the other v1.0 boards.

### D-ECO-LM and C.2-ECO-LM v1.0 (not built or tested)

New boards: the low-cost ones with an LM66200 instead of the two diodes. The D-ECO-LM also has a 2-layer version.

### White LED resistor, 26/12/2026

On the D-ECO, D-ECO-2L and C.2-ECO, R6 goes from 330 Ω to **10 kΩ**: with 330 Ω the LED would be too bright and use more current than needed. Only the BOM changes; the gerbers are the same. If you have already ordered them, they work just the same.

### D-ECO v1.0 (not built or tested)

New board: D on 4 layers, with basic parts and a USB connector that sits on top. Its RAW is the battery. Its v1.0 does **not** have the fault of the other v1.0 boards. There is also a 2-layer version, the D-ECO-2L.

### C.2-ECO v1.0 (not built or tested)

New board: C.2 on 2 layers, with basic parts and a USB connector that sits on top. Its RAW is the battery. Its v1.0 does **not** have the fault of the other v1.0 boards.

### v2.1, MaxMicro only (not built or tested)

- **The 0.5 A charging setting is now certain**: the resistor that selects it (R24) goes from 100 kΩ to 10 kΩ.
- New capacitor (C23) 3 mm from the charger, whose own capacitors were 7 mm away or more.
- **Smaller voltage spike when you plug in USB**: C1 is now 22 µF with a 0.47 Ω resistor in series (R25). By calculation, a live 1 m cable used to give over 7 V and now gives about 5.6 V.
- MaxMicro D: capacitor at the input of the CH32 regulator (C24).
- MaxMicro D: **8 MHz oscillator for USB** (Y1), on the bottom side. For it to have any effect you must flash [our DAPLink build](maxmicro/MaxMicro-D/README.en.md#the-usb-oscillator), only tested in a simulator.
- MaxMicro E: capacitor next to the module's supply pin (C24).
- Brighter green LED.

The pins are the same as on v2.0.

### v2.0 (not built or tested)

- **RAW is the battery**, as on the Pro Micro nRF52840. New `-5V` version for anyone who wants the 5 V output.
- Rev G: the `RAW` pad is now called `5V`. Its connection does not change.
- USB-C CC resistors rotated to shorten their connection, and USB lines rerouted so they pass through the ESD protection. The MaxMicro boards are not affected.
- Full name and version on the silkscreen.

**Known faults, not fixed yet:**

| Fault | Boards |
|---|---|
| The CH32V203 has no crystal, and its internal clock does not meet the accuracy USB requires | D, D-NC, D-ECO and G. The MaxMicro D v2.1 already has an oscillator |
| The ME54BS13 module has no capacitor next to its supply pin | E, E-NC and E-ECO. Fixed on the MaxMicro E v2.1 |
| The USB 5 V line can spike above 6 V when you plug in a USB-A cable that is already live. This does not happen with a USB-C to C charger | All. Reduced on the MaxMicro v2.1, although a short, good cable would still reach about 6 V |
| The 0.5 A setting might be misread, charging at 2 A with no jumper closed. Measure the current before using a small battery | MaxMicro v2.0. Fixed in v2.1 |
| The clear area around the ceramic antenna is smaller than recommended | F, F-NC and MaxMicro F |

### v1.0 (25/12/2026)

First release, with no number on the silkscreen. **Do not build it.**

## Regenerating a `-5V` version

```powershell
powershell -ExecutionPolicy Bypass -File tools\variante-5v.ps1 D
```

It rebuilds `rev-D/D-5V/` from the files in `rev-D/D/`. Any board name that has a `-5V` version works, for example `MaxMicro-D`. Its own tracks are in `tools/route_5v.json`, inside the normal board's folder.
