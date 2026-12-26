<div align="center">

**🇪🇸 Español** · [🇬🇧 English](README.en.md)

# 📡 PM‑nRF54L15

**Un Pro Micro nRF52840, pero con nRF54.**<br>
Placas de 18 × 33 mm para nodos Meshtastic, con USB‑C y carga LiPo.<br>
Se pinchan donde iba tu Pro Micro nRF52840.

![Estado](https://img.shields.io/badge/estado-sin%20fabricar%20ni%20probar-orange)
![Meshtastic](https://img.shields.io/badge/Meshtastic-compila,%20sin%20probar-yellow)
![KiCad](https://img.shields.io/badge/KiCad-10-314CB0?logo=kicad&logoColor=white)
[![Licencia](https://img.shields.io/badge/licencia-CERN--OHL--S--2.0-blue)](LICENSE)

<img src="docs/hero.png" alt="Rev D, MaxMicro D, rev F y rev G a la misma escala" width="100%">

[Elige placa](#-elige-tu-placa) · [Pinout](#-pinout) · [Fabricarla](#-fabricarla) · [Grabarla](#-grabarla) · [Estado](#-estado) · [Versiones](VERSIONES.md)

</div>

> [!WARNING]
> **Nadie ha fabricado ni probado todavía ninguna de estas placas.** Pasan las comprobaciones de KiCad sin errores, pero tienen [fallos conocidos](VERSIONES.md#cambios). Si pides, empieza por pocas.

> [!CAUTION]
> **¿Pediste placas antes de la v2.0?** Son las que no llevan número de versión en la serigrafía. **No conectes nunca una batería a su pin RAW**: se sobrecargaría, con riesgo de incendio. Usa B+ y B-. [Qué hacer con ellas](VERSIONES.md#tienes-una-placa-v10).

## 🔀 Elige tu placa

| Busco… | Placa |
|---|---|
| Sustituir un Pro Micro nRF52840 sin complicarme | ⭐ [**Rev D**](ch32v203/) |
| Cargar una batería grande más rápido, hasta 2 A | [**MaxMicro D**](maxmicro/ch32v203/) |
| Que el montaje en JLCPCB salga barato y soldar yo el módulo | [**Rev D-ECO**](ch32v203-economica/) o [**C.2-ECO**](stm32c071-economica/) |
| Un nodo completo, con la radio LoRa incluida | [**Rev G**](e80-lr2021/). No se pincha en un zócalo de Pro Micro |
| USB nativo, sin un segundo chip | [**Rev E**](nrf54lm20a/), en módulo, o [**rev F**](nrf54lm20a-chip/), con el chip desnudo |

**Si dudas, la rev D.** Estas son todas:

| Placa | Micro | USB | Carga | Piezas |
|---|---|---|---|---|
| ⭐ [**D**](ch32v203/) | nRF54L15, módulo Ebyte E73 | CH32V203 | 100 o 470 mA | 30 |
| [**D-ECO**](ch32v203-economica/), económica | nRF54L15, módulo Ebyte E73 | CH32V203 | 100 o 400 mA | 30 |
| [**C.2**](stm32c071/) | nRF54L15, módulo Ebyte E73 | STM32C071 | 100 o 470 mA | 29 |
| [**C.2-ECO**](stm32c071-economica/), económica | nRF54L15, módulo Ebyte E73 | STM32C071 | 100 o 400 mA | 29 |
| [**E**](nrf54lm20a/) | nRF54LM20A, módulo Minew | Nativo | 100 o 470 mA | 27 |
| [**F**](nrf54lm20a-chip/) | nRF54LM20A, chip desnudo | Nativo | 100 o 470 mA | 48 |
| [**G**](e80-lr2021/), con radio LR2021 | nRF54L15, módulo Ebyte E73 | CH32V203 | 100 o 470 mA | 36 |
| [**MaxMicro D**](maxmicro/ch32v203/) | Como la D | CH32V203 | 0,5, 1 o 2 A | 41 |
| [**MaxMicro C.2**](maxmicro/stm32c071/) | Como la C.2 | STM32C071 | 0,5, 1 o 2 A | 37 |
| [**MaxMicro E**](maxmicro/nrf54lm20a/) | Como la E | Nativo | 0,5, 1 o 2 A | 36 |
| [**MaxMicro F**](maxmicro/nrf54lm20a-chip/) | Como la F | Nativo | 0,5, 1 o 2 A | 56 |

La corriente se elige con un puente de estaño; sin tocar nada, es la más baja. Comprueba la que admite tu batería.

### 🔖 Versiones de cada placa

Comparten pines y firmware con la normal. El nombre completo va en la cara inferior de cada placa.

| En el nombre | Qué cambia | Dónde está |
|---|---|---|
| *(nada)* | RAW es la batería, como en el Pro Micro nRF52840. **Si dudas, esta** | La carpeta de la placa |
| **`-5V`** | RAW saca unos 4,7 V con el USB conectado. No reemplaza a un Pro Micro | `5v/`, en todas menos la G y las económicas |
| **`-NC`** | Sin cargador: el USB no carga la batería | [D](ch32v203-sin-cargador/), [C.2](stm32c071-sin-cargador/), [E](nrf54lm20a-sin-cargador/) y [F](nrf54lm20a-chip-sin-cargador/) |
| **`-2L`** | 2 capas en vez de 4: más barata y experimental | `2capas/`, en la C.2, C.2-NC, D-NC, D-ECO, E y E-NC. [Léelo antes](VERSIONES.md#versiones-de-2-capas) |

### 💶 Económicas: D-ECO y C.2-ECO

<img src="ch32v203-economica/docs/caras.png" alt="Las dos caras de la D-ECO, con el USB apoyado encima" width="65%">

La D y la C.2 adaptadas al montaje económico de JLCPCB. Mismos pines y mismo firmware.

- **El módulo nRF lo sueldas tú**, con aire caliente o placa calefactora: los contactos quedan debajo.
- El montaje tiene unos costes fijos de 22 a 25 $ por pedido, frente a unos 64 $ de las normales. No incluye piezas, placa ni envío.
- El USB va apoyado encima, así que son más altas por ese lado.

| | [**D-ECO**](ch32v203-economica/) | [**C.2-ECO**](stm32c071-economica/) |
|---|---|---|
| Capas | 4, o [2 en la `-2L`](ch32v203-economica/2capas/) | 2 |
| Piezas con suplemento en JLCPCB | 5 | 4 |
| Firmware del chip USB | DAPLink, ya existente | Propio, probado solo en simulador |

### ⚡ [MaxMicro](maxmicro/)

<img src="maxmicro/ch32v203/docs/caras.png" alt="Las dos caras de la MaxMicro D, con el cargador por debajo" width="65%">

Pensadas para **nodos portátiles**: el mismo tamaño y los mismos pines, con un cargador de hasta 2 A en la cara inferior.

- Llevan piezas por las dos caras y sobresalen entre 1 y 1,5 mm por debajo.
- A 2 A necesitan una batería de 2000 mAh o más y un cargador USB de 3 A.
- No miden la temperatura de la batería: no la cargues a 0 °C o menos.
- La MaxMicro D lleva un oscilador para el USB, que necesita [su propio DAPLink](maxmicro/ch32v203/README.md#el-oscilador-del-usb).

### 📻 Rev G: radio incluida

<img src="e80-lr2021/docs/caras.png" alt="Las dos caras de la rev G, con el módulo LR2021 por debajo" width="65%">

La rev D con un módulo **Ebyte E80 (LR2021)** soldado por debajo: 868/915 MHz y 2,4 GHz, con un conector IPEX por banda. En vez de agujeros tiene [pads para soldar cables](e80-lr2021/README.md#pads-usb-arriba-componentes-a-la-vista). El E80 se compra aparte y falta confirmar cómo conmuta la antena: lee [qué comprobar antes de pedirla](e80-lr2021/README.md#comprobar-antes-de-pedir).

<details>
<summary><b>¿D o C.2? El chip USB</b></summary>
<br>

<img src="docs/variantes.png" alt="Las dos variantes, CH32V203 y STM32C071" width="100%">

El nRF54L15 no tiene USB. Un segundo chip hace de programador y de puerto serie:

| | ⭐ **D**: CH32V203 | **C.2**: STM32C071 |
|---|---|---|
| Firmware del chip USB | **Ya existe**: [DAPLink](https://github.com/XIVN1987/DAPLink) | [Propio](stm32c071/firmware/README.md), probado solo en simulador |
| Precio del chip¹ | **0,72 $** | 2,91 $ |
| Con batería | **Apagado y aislado del nRF** | Su firmware lo apaga |
| Lectura de batería | Divisor de la placa base | Divisor de la placa base o propio |
| Primera grabación | Con el puente `BOOT` | USB directo |

¹ Precio unitario en JLCPCB el 25/12/2026.

</details>

<details>
<summary><b>¿E o F? Módulo o chip desnudo</b></summary>
<br>

<img src="nrf54lm20a-chip/docs/caras.png" alt="Las dos caras de la rev F, con el nRF54LM20A desnudo" width="65%">

| | **E**: con módulo | **F**: chip desnudo |
|---|---|---|
| Qué lleva | Minew ME54BS13 | nRF54LM20A-QGAA, antena cerámica o IPEX |
| Radio Bluetooth | La del módulo | **Sin ajustar**: hay que medirla |
| Tamaño | La antena sobresale 4,2 mm | 18 × 33 mm |
| Dónde se compra | Minew; sin existencias en LCSC | DigiKey, Farnell o TME; no está en LCSC |

Su firmware se apoya en soporte del nRF54LM20A que aún no está integrado en Meshtastic, y la primera grabación necesita una sonda SWD externa.

</details>

## 📌 Pinout

<img src="ch32v203/docs/pinout.png" alt="Pinout de la rev D" width="100%">

El recuadro de color es el nombre en el Pro Micro nRF52840 (`006` = P0.06, `104` = P1.04). Debajo está el pin real del nRF54L15. Las funciones son las de la variante `nrf52_promicro_diy_tcxo` de Meshtastic, la de las placas [fakeTec](https://github.com/sqtactical/FakeTec_2.4G).

Por fuera, todas son iguales menos la [rev G](e80-lr2021/README.md). Por dentro cambian algunos pines, así que **cada placa necesita su propia compilación**. Ningún pin de señal admite 5 V.

<details>
<summary><b>Diferencias con un Pro Micro nRF52840</b></summary>

- Faltan los 3 pads centrales (101, 102 y 107). Afecta a la pantalla E‑ink y al encoder de algunas placas.
- VCC está siempre encendido. En el original se puede cortar con P0.13.

</details>

<details>
<summary><b>Pines internos que cambian entre la D y la C.2</b></summary>

| Señal | D | C.2 |
|---|---|---|
| Batería (pin 031) | P1.13 / AIN6 | P1.14 / AIN7 |
| BUSY (pin 029) | P1.12 | P1.13 |
| Consola, TX del nRF | P1.04 | P1.12 |
| Consola, RX del nRF | P1.14 | P1.11 |

Los de las rev E y F están en sus README.

</details>

## 🏭 Fabricarla

Cada placa y cada versión tienen su carpeta `fabricacion/`:

| Archivo | Para qué |
|---|---|
| `gerbers.zip` | La placa: 1,6 mm y 4 capas, o 2 en las `-2L` y la C.2-ECO |
| `BOM.csv` y `CPL.csv` | El montaje, con referencias LCSC |
| `esquema.pdf` | Ver el esquema sin KiCad |

Antes de pedir:

1. **Consigue el módulo o el chip principal.**
   - D, C.2 y G: reserva el E73 en JLCPCB con «Pre-order». El E80 de la G se compra aparte.
   - D-ECO y C.2-ECO: compra aparte el E73 y [suéldalo tú](ch32v203-economica/README.md#soldar-el-módulo). No está en la BOM.
   - E y F: compra aparte el módulo Minew o el nRF54LM20A y envíalo al montador.
2. **Revisa las existencias** del resto de la BOM y las rotaciones en la previsualización del montaje.
3. **Imprime la placa a escala 1:1** y compárala con tu módulo y tu Pro Micro.
4. **Prueba el conector USB con una muestra**: su plano recomienda placa de 0,8 mm y aquí se usa 1,6 mm. En las económicas no hace falta: llevan otro conector.

En la rev F, lee antes el [aviso sobre la radio](nrf54lm20a-chip/README.md). Para EasyEDA Pro, importa `easyeda/importar-en-easyeda.zip`; las `-2L` y las económicas no lo llevan.

## 💾 Grabarla

| Placas | Primera vez | Después |
|---|---|---|
| D, D-ECO, G y MaxMicro D | Por USB: primero el chip CH32V203 y luego el nRF ([pasos](ch32v203/README.md#programación)) | Puerto serie o Bluetooth |
| C.2, C.2-ECO y MaxMicro C.2 | Por USB: primero [el STM32](stm32c071/firmware/README.md#grabarlo) y luego el nRF | Puerto serie o Bluetooth |
| E, F y sus MaxMicro | Con una sonda SWD externa ([pasos](firmware/README.md#nrf54lm20a-rev-e-y-f)) | USB |

El firmware está en [`firmware/`](firmware/README.md): Meshtastic, Jentastic y el cargador de arranque. Los binarios de otras placas nRF54L15 no sirven.

## 🚧 Estado

**Hecho, sin probar en una placa real:** todos los esquemas, placas y archivos de fabricación. El firmware de Meshtastic y Jentastic compila para todas. El del STM32C071 y el DAPLink de la MaxMicro D pasan sus pruebas en un simulador.

**Falta:**

- [ ] Fabricar y probar la primera placa, y el firmware en ella
- [ ] Corregir los [fallos conocidos](VERSIONES.md#cambios)
- [ ] Confirmar los giros de montaje de las económicas en JLCPCB
- [ ] Medir la carga, el calor y el ruido de las MaxMicro
- [ ] Confirmar el conmutador de antena del E80 en la rev G
- [ ] Ajustar la radio de la rev F con un analizador
- [ ] Portar OxiMesh ([plan](firmware/oximesh-plan.md))

¿Montas una o encuentras un fallo? [Abre una incidencia](https://github.com/sqtactical/PM-nRF54L15/issues) con el nombre completo de la placa.

<details>
<summary><b>Cómo funciona por dentro</b></summary>

Las rev D, C.2 y G. En las E y F, el USB va directo al nRF54LM20A. La radio va en la placa base, salvo en la G.

```mermaid
flowchart LR
    USB[USB-C] --> CHIP["Chip USB<br>CH32V203 o STM32C071"]
    CHIP -- SWD --> NRF[nRF54L15]
    CHIP -- Serie --> NRF
    USB --> CHG[Cargador] --> BAT[(LiPo)]
    USB --> REG[Regulador 3,3 V]
    BAT --> REG --> NRF
    NRF -- SPI --> RADIO[Radio LoRa]
    NRF --> GPS[GPS, I2C y botón]
```

</details>

<details>
<summary><b>Carpetas del repositorio</b></summary>

```text
ch32v203/            Rev D
stm32c071/           Rev C.2
nrf54lm20a/          Rev E
nrf54lm20a-chip/     Rev F
e80-lr2021/          Rev G
*-sin-cargador/      Las -NC
*-economica/         Las -ECO
maxmicro/            Las MaxMicro
  ├─ ch32v203/       MaxMicro D
  ├─ stm32c071/      MaxMicro C.2
  ├─ nrf54lm20a/     MaxMicro E
  └─ nrf54lm20a-chip/  MaxMicro F

Dentro de cada placa:
  ├─ hardware/       Proyecto de KiCad 10
  ├─ fabricacion/    Gerbers, BOM, CPL y esquema en PDF
  ├─ 5v/             La versión -5V
  ├─ 2capas/         La versión -2L, donde la hay
  ├─ easyeda/        Archivo para importar en EasyEDA Pro
  ├─ docs/           Imágenes
  └─ tools/          Scripts que generan el esquema y la placa
firmware/            Meshtastic, Jentastic y cargador de arranque
```

</details>

## 📄 Licencia

Copyright © 2026 sqtactical. Este diseño se publica bajo la licencia [CERN-OHL-S-2.0](LICENSE). Los parches de `firmware/` siguen la [licencia de cada proyecto](firmware/README.md#licencia).

Puedes usarlo, fabricarlo, modificarlo y venderlo. Si distribuyes placas o una versión modificada, tienes que publicar el diseño completo con la misma licencia y conservar estos avisos. Se ofrece **sin ninguna garantía**.

Origen del diseño: <https://github.com/sqtactical/PM-nRF54L15>

<sub>Las imágenes usan modelos simplificados de algunas piezas. El color negro es solo una propuesta. Proyecto independiente, sin relación con Meshtastic, Nordic, Ebyte ni Minew.</sub>
