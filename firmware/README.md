[← Volver al inicio](../README.md) · [🇬🇧 English](README.en.md)

# Firmware para PM-nRF54L15

> [!WARNING]
> Meshtastic y Jentastic **compilan, pero no se han probado en ninguna placa**.

| Firmware | Parche | Se aplica sobre | Memoria nRF54L15 | Memoria nRF54LM20A |
|---|---|---|---|---|
| [Meshtastic](https://github.com/meshtastic/firmware) 2.8.4 | [meshtastic.patch](meshtastic.patch) | `develop`, commit `566e23b` | 53 % | 41 % |
| [Jentastic](https://github.com/derpyspike/jentastic) 2.8.303 | [jentastic.patch](jentastic.patch) | `main`, commit `e3c95dc` | 71 % | 55 % |
| [Cargador de arranque](https://github.com/meshtastic/nRF54_Bootloader) | [nrf54_bootloader.patch](nrf54_bootloader.patch) | etiqueta `v0.3.0` | 78 % | |
| [Cargador nRF54LM20A](https://github.com/cvaldess/nRF54_Bootloader) | [nrf54lm20a_bootloader.patch](nrf54lm20a_bootloader.patch) | etiqueta `v0.5.0-lm20dk.1` | | 61 % |
| [OxiMesh](https://github.com/derpyspike/oximesh) | [Solo el plan](oximesh-plan.md) | `main`, commit `bc55ac6` | | |

Cada placa necesita su compilación, porque cambian la consola, BUSY y la batería. Las versiones sin cargador de batería y las MaxMicro usan la misma que su placa base:

| Placa | Chip | Entorno de PlatformIO |
|---|---|---|
| Rev D, CH32V203 | nRF54L15 | `promicro_nrf54l15_ch32v203` |
| Rev C.2, STM32C071 | nRF54L15 | `promicro_nrf54l15_stm32c071` |
| Rev G, nodo con E80 LR2021 | nRF54L15 | `promicro_nrf54l15_e80` |
| Rev E, módulo Minew | nRF54LM20A | `promicro_nrf54lm20a_module` |
| Rev F, chip desnudo | nRF54LM20A | `promicro_nrf54lm20a_chip` |

## Compilar

Con git y [PlatformIO](https://platformio.org/), desde una carpeta de ruta corta y cambiando la ruta del parche por la tuya:

```sh
git clone --branch develop --recurse-submodules https://github.com/meshtastic/firmware.git
cd firmware
git checkout 566e23b
git submodule update --init --recursive
git apply ruta/al/meshtastic.patch
pio run -e promicro_nrf54l15_ch32v203
```

El `firmware-….hex` de `.pio/build/<entorno>/` lleva dentro el cargador de arranque, el SoftDevice y el firmware. Se graba por SWD en un módulo vacío.

Para Jentastic cambia el repositorio, la rama, el commit y el parche.

> [!IMPORTANT]
> No uses el cargador de arranque que PlatformIO trae por defecto. Su botón DFU está en P1.13, que aquí es BUSY o la batería, y podría dejar la placa siempre en modo DFU. Los parches ya lo sustituyen por uno propio de cada placa.

## nRF54LM20A: rev E y F

> [!WARNING]
> El soporte de este chip **aún no está integrado en Meshtastic**. Se apoya en ramas de terceros en revisión ([#12130](https://github.com/meshtastic/firmware/pull/12130)), fijadas a versiones concretas. Su autor las probó en la placa de Nordic, no en estas.

- **La primera vez**, graba `firmware-….hex` con una sonda SWD. Lleva todo dentro.
- **Después, por USB**: mantén pulsado el botón (pin 100) al encender y copia `firmware-….uf2` en la unidad que aparece, `PM54E-BOOT` o `PM54F-BOOT`. También vale `pio run -t upload` o Bluetooth.
- **No mezcles los dos firmware**: la rev E y la F tienen pines distintos.
- **Consola** por el USB del propio chip. El GPS y los pines 006/008 tienen cada uno su puerto serie.
- **Cristales**: usa los dos de la placa. En la rev F, el firmware ajusta sus condensadores internos a los valores de Nordic (15 y 17 pF por pata), que habría que afinar midiendo.
- **Presencia de USB**: se lee en un registro que Nordic no documenta, el mismo que usa Zephyr.

## Qué incluye

- Los pines y las radios de `nrf52_promicro_diy_tcxo`: SX1262, SX1268, LLCC68, RF95, LR1121 y LR2021, detectadas al arrancar. La rev G solo lleva LR2021.
- GPS en su propio puerto serie. La consola USB y los pines 006/008 quedan libres para lo suyo.
- En Jentastic, además, la causa de reinicio, la identificación del chip y el comando `FS` adaptados a los dos chips.

## Límites conocidos

- En el nRF54L15 usa el oscilador RC de 32 kHz, como el Pro Micro original. Gasta algo más que un cristal.
- En el nRF54L15 el botón se lee por sondeo: el núcleo Arduino solo tiene interrupciones en el puerto P1.
- En la CH32V203, la batería se lee por el pin 031 y necesita el divisor de la placa base.
- En la rev G, la tabla del conmutador de antena del E80 viene de Jentastic y está sin confirmar: el manual de Ebyte no la da.
- La copia «Oxi Backup» de Jentastic no está disponible en ninguno de los dos chips.
- El [firmware del STM32C071](../rev-C.2/C.2/firmware/README.md), el chip USB de esa placa, tampoco se ha probado en hardware.

## Qué probar primero

1. Arranque, LED y consola serie.
2. Detección de la radio y un mensaje con otro nodo.
3. Bluetooth y emparejamiento.
4. GPS y lectura de la batería.
5. Apagado, despertar con el botón y entrada en modo DFU.

## Licencia

Los parches modifican proyectos ajenos y siguen **la licencia de cada uno**, no la CERN-OHL-S de la placa: Meshtastic, GPL-3.0; Jentastic, AGPL-3.0; cargador de arranque, MIT. Los dos primeros incluyen el cargador de arranque ya compilado.
