[← Rev C.2](../README.en.md) · [Start](../../README.en.md) · [🇪🇸 Español](README.md)

# C.2-ECO-LM

[**C.2-ECO**](../C.2-ECO/README.en.md) with an **LM66200** instead of the two diodes that choose between USB and battery. 2 layers. Same pins and same firmware. **Not built or tested.**

| | C.2-ECO | C.2-ECO-LM |
|---|---|---|
| USB or battery path | Diodes D1 and D2: they lose about 0.3 V | LM66200 (U8): 40 mΩ, about 4 mV at 100 mA |
| With a low battery | Shuts down earlier | Uses more of the charge |
| Its own consumption | Diode leakage | 1.3 µA typical, 3.7 µA maximum up to 85 °C |
| Maximum USB voltage | 5.5 V, because of the regulator | 5.5 V |
| Non-basic parts | 4 | 5, if JLCPCB charges extra for the LM66200 (C3235556). Check when ordering |

The LM66200 always passes the higher voltage. It does not protect against reversed battery polarity.

- `fabricacion/`: gerbers, BOM, CPL and schematic PDF. Do not mix them with those of other boards.
- `hardware/`: KiCad 10 project.
- `easyeda/`: native EasyEDA Pro project, [PM-nRF54-C.2-ECO-LM.epro2](easyeda/PM-nRF54-C.2-ECO-LM.epro2), and a zip to import the KiCad one.

When ordering, check in the preview the rotation of U2 to U5, U8, J1, LED1 and LED2. For everything else, including soldering the module, see the [C.2-ECO page](../C.2-ECO/README.en.md#ordering-it).
