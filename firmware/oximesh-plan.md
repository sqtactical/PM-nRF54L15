[← Volver a firmware](README.md)

# OxiMesh en nRF54L15: plan de porteo

Estado: **solo plan**. No hay código escrito ni compilado.
Revisado sobre `derpyspike/oximesh` `main` en `bc55ac6`. Su `docs/PLAN.md` (línea 75) cita el nRF54 en
una lista con otras plataformas que no son ESP32-S3 ni nRF52840.

## Qué se aprovecha

- Toda la lógica común: `oximesh-node`, `-mesh`, `-phone`, `-radio`, `-radio-sx126x`, `-meshcore`, `-rnode`, `-store`.
- `embassy-nrf` 0.11, la versión que ya usa OxiMesh, incluye `nrf54l15-app-s` con SPIM, TWIM, UARTE, SAADC,
  GPIOTE20/30, WDT, RRAMC y el reloj `time-driver-grtc`.
- `trouble-host`, ya copiado en `vendor/` y usado por el firmware ESP32-S3.

## Qué cambia frente al nRF52840

| Pieza | nRF52840 hoy | nRF54L15 |
|---|---|---|
| Compilador | `thumbv7em-none-eabihf` | `thumbv8m.main-none-eabihf` |
| Bluetooth | `nrf-softdevice` + S140 (`ble_s140.rs`, 2029 líneas) | `nrf-sdc` + `trouble-host`, partiendo de `ble_task.rs` del ESP32-S3 (766 líneas) |
| App del teléfono por cable | USB CDC (`phone_task.rs`) | UART hacia el chip USB: el nRF54L15 no tiene USB |
| Memoria interna | NVMC o llamadas a S140, páginas de 4 KB | RRAMC. `nrf-sdc` necesita coordinar las escrituras con la radio (MPSL) |
| Mapa de memoria | app en `0x26000`/`0x27000`, datos en `0xED000` | app en `0x8000` si se conserva nuestro cargador; zona de datos por definir |
| Números aleatorios | periférico RNG | CRACEN |
| Reloj | RTC1 | GRTC |
| Watchdog, reinicio, registro de fallos | WDT, POWER y ensamblador propios del nRF52 | WDT31, RESET y registros nuevos |
| Actualización | UF2 y DFU con tipo `0x0052` | DFU serie con tipo `0x0054`, sin UF2 |

## Pasos

1. **Placa y herramientas.** Familia `nrf54` en `boards/codegen.rs` y `xtask` (validación, `target`, empaquetado DFU) y
   dos `board.toml`. *Hecho cuando:* `cargo xtask boards` las lista y pasan las pruebas de `xtask`.
2. **Arranque mínimo.** Crate `oximesh-fw-nrf54` con `memory.x`, GRTC, LED, watchdog y registro por UART.
3. **Nodo sin Bluetooth.** Almacenamiento sobre RRAMC, app por UART, radio por SPIM00, GPS, batería e I2C.
   *Hecho cuando:* un nodo se configura por USB y habla con otro Meshtastic.
4. **Bluetooth.** `nrf-sdc` + `trouble-host`: servicio Meshtastic, emparejamiento y, después, MeshCore y RNode.
5. **Extras.** Pantalla, registro de fallos, bajo consumo e imágenes de publicación.

Conviene hacer 1-3 en un crate nuevo, no con `cfg` dentro del de nRF52: casi todo `lib.rs` y `firmware.rs` toca
registros que no existen en el nRF54.

## Riesgos

- **Versiones.** `nrf-sdc` 0.4.0 usa `bt-hci` 0.11 y `embassy-sync` 0.9; OxiMesh usa `bt-hci` 0.9 y `embassy-sync` 0.8.
  Hay que buscar una revisión anterior compatible con nRF54L15 o actualizar `trouble-host` para todo el proyecto.
- **SoftDevice.** `nrf-sdc` va enlazado dentro de la app y no usa el s145 del cargador. Pasar de Meshtastic a OxiMesh puede
  exigir regrabar la memoria completa por SWD.
- **Botón y pines.** P2 no tiene interrupciones. El botón (P0.01) sí las tiene con Embassy, por GPIOTE30.
- **Prueba real.** Radio, Bluetooth, consumo y escritura en RRAM solo se pueden validar con una placa.

## Pines para `board.toml`

| Clave | CH32V203 | STM32C071 |
|---|---|---|
| `radio.cs` / `sck` / `mosi` / `miso` | P1_10 / P2_01 / P2_02 / P2_04 | igual |
| `radio.reset` / `dio1` / `rxen` | P2_07 / P1_09 / P2_03 | igual |
| `radio.busy` | P1_12 | P1_13 |
| `battery` (multiplicador) | P1_13 (1.73) | P1_04 (2.0) |
| `gps_tx` / `gps_rx` / `gps_enable` | P1_07 / P1_08 / P2_08 | igual |
| `led` (activo alto) / botón | P2_00 / P0_01 | igual |
| I2C SDA / SCL | P0_03 / P0_04 | igual |
| Consola TX / RX (nuevo) | P1_04 / P1_14 | P1_12 / P1_11 |

## Herramientas que faltan

`rustup` con Rust 1.95 o posterior y el objetivo `thumbv8m.main-none-eabihf`. Es probable que `nrf-sdc` necesite además
libclang, porque genera sus enlaces a partir de las cabeceras de Nordic.
