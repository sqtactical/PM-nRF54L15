[← Volver al inicio](../README.md) · [🇬🇧 English](README.en.md)

# Firmware para PM-nRF54L15

> [!WARNING]
> Meshtastic y Jentastic **compilan, pero no se han probado en ninguna placa**.

| Firmware | Parche | Se aplica sobre | Memoria ocupada |
|---|---|---|---|
| [Meshtastic](https://github.com/meshtastic/firmware) 2.8.4 | [meshtastic.patch](meshtastic.patch) | `develop`, commit `566e23b` | 53 % |
| [Jentastic](https://github.com/derpyspike/jentastic) 2.8.303 | [jentastic.patch](jentastic.patch) | `main`, commit `e3c95dc` | 71 % |
| [Cargador de arranque](https://github.com/meshtastic/nRF54_Bootloader) | [nrf54_bootloader.patch](nrf54_bootloader.patch) | etiqueta `v0.3.0` | 78 % |
| [OxiMesh](https://github.com/derpyspike/oximesh) | [Solo el plan](oximesh-plan.md) | `main`, commit `bc55ac6` | |

Cada placa necesita su compilación, porque cambian la consola, BUSY y la batería. Las versiones sin cargador de batería usan la misma que su original:

| Placa | Entorno de PlatformIO |
|---|---|
| CH32V203 | `promicro_nrf54l15_ch32v203` |
| STM32C071 | `promicro_nrf54l15_stm32c071` |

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

## Qué incluye

- Los pines y las radios de `nrf52_promicro_diy_tcxo`: SX1262, SX1268, LLCC68, RF95, LR1121 y LR2021, detectadas al arrancar.
- GPS en su propio puerto serie. La consola USB y los pines 006/008 quedan libres para lo suyo.
- En Jentastic, además, la causa de reinicio, la identificación del chip y el comando `FS` adaptados al nRF54L15.

## Límites conocidos

- Usa el oscilador RC de 32 kHz, como el Pro Micro original. Gasta algo más que un cristal.
- El botón se lee por sondeo: el núcleo Arduino solo tiene interrupciones en el puerto P1.
- En la CH32V203, la batería se lee por el pin 031 y necesita el divisor de la placa base.
- La copia «Oxi Backup» de Jentastic no está disponible en el nRF54L15.
- El [firmware del STM32C071](../stm32c071/firmware/README.md), el chip USB de esa placa, tampoco se ha probado en hardware.

## Qué probar primero

1. Arranque, LED y consola serie.
2. Detección de la radio y un mensaje con otro nodo.
3. Bluetooth y emparejamiento.
4. GPS y lectura de la batería.
5. Apagado, despertar con el botón y entrada en modo DFU.

## Licencia

Los parches modifican proyectos ajenos y siguen **la licencia de cada uno**, no la CERN-OHL-S de la placa: Meshtastic, GPL-3.0; Jentastic, AGPL-3.0; cargador de arranque, MIT. Los dos primeros incluyen el cargador de arranque ya compilado.
