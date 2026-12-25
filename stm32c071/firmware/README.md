[← Volver a la placa](../README.md) · [🇬🇧 English](README.en.md)

# Firmware del chip USB (STM32C071G8U6)

Convierte el STM32 en puerto serie y programador del nRF54L15. Vale para la [rev C.2](../README.md) y para la [C.2-NC, sin cargador](../../stm32c071-sin-cargador/README.md).

> [!WARNING]
> **Compila y pasa las pruebas en un simulador, pero no se ha probado en ninguna placa.**

## Qué hace

- **Puerto serie USB** hacia la consola del nRF, de 733 baudios a 3 Mbaudios.
- **Programador CMSIS-DAP v2** por SWD, para pyOCD, OpenOCD o probe-rs. En Windows no pide controladores.
- **Entrada en DFU del nRF sin tocar botones**: al cerrar el puerto a 1200 baudios da el doble reset que espera su cargador de arranque.
- **Se apaga sin USB** (modo Shutdown) y arranca de nuevo al conectarlo.

Abrir o cerrar la consola a cualquier otra velocidad no reinicia el nRF.

## Grabarlo

El archivo ya compilado es [`release/pm-nrf54l15-usb-stm32c071.bin`](release/pm-nrf54l15-usb-stm32c071.bin).

1. Conecta la placa por USB. Con la memoria vacía, el STM32 arranca solo en DFU.
2. Grábalo con STM32CubeProgrammer en la dirección `0x08000000`, o con [dfu-util](https://dfu-util.sourceforge.net/):

```sh
dfu-util -a 0 -s 0x08000000:leave -D pm-nrf54l15-usb-stm32c071.bin
```

**Para actualizarlo** no hay que abrir nada: abre y cierra el puerto a 1234 baudios y vuelve a DFU. En PowerShell, con tu puerto en lugar de `COM5`:

```powershell
$p = New-Object IO.Ports.SerialPort COM5,1234; $p.DtrEnable = $true; $p.Open(); $p.Close()
```

Si algo sale mal, se recupera por SWD con una sonda externa: `SD` es SWDIO, `BT` es SWCLK y `RS` es el reset. Sin USB el chip está apagado, así que conecta el USB o usa «connect under reset».

## Usarlo

Grabar el nRF por primera vez:

```sh
pyocd load -t nrf54l --erase chip firmware.hex
```

Para actualizarlo por puerto serie, cierra el puerto a 1200 baudios o usa la opción `--touch 1200` de `adafruit-nrfutil`.

## Compilar y probar

Con [PlatformIO](https://platformio.org/), desde esta carpeta. Las pruebas necesitan [Node.js](https://nodejs.org/) 18 o posterior:

```sh
pio run
node test/run.js .pio/build/usb/firmware.bin
```

`test/sim.js` ejecuta el binario real en un STM32C071 simulado, con un PC y un nRF54 virtuales. Comprueba la enumeración USB, el puerto serie con carga, la lectura y escritura por SWD, los resets, el apagado y órdenes al azar. **No sustituye a una placa**: no simula señales eléctricas, consumo ni errores del chip.

## Qué comprobar en la primera placa

1. Que Windows, Linux o macOS reconocen los dos dispositivos.
2. El consumo con batería y sin USB, y que despierta al conectarlo.
3. Que pyOCD lee y graba el nRF54L15.
4. Que el salto al DFU del STM32 (1234 baudios) funciona.
5. La actualización del nRF a 1200 baudios.

## Licencias

El código de `src/` y `test/` es MIT. `third_party/` mantiene las suyas: TinyUSB, MIT; CMSIS y CMSIS-DAP de Arm, Apache-2.0; cabeceras de ST, Apache-2.0.

El identificador USB `1209:0001` es el de pruebas de [pid.codes](https://pid.codes/). Si vas a repartir placas, pide uno propio.
