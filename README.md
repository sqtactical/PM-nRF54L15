<div align="center">

**🇪🇸 Español** · [🇬🇧 English](README.en.md)

# 📡 PM‑nRF54L15

**Un Pro Micro nRF52840, pero con nRF54.**<br>
Placas compatibles pin a pin para nodos Meshtastic, con USB‑C y carga LiPo.<br>
Con nRF54L15 y programador integrado, o con nRF54LM20A y USB nativo.<br>
Y un nodo completo, con la radio LR2021 ya en la placa.

![Estado](https://img.shields.io/badge/estado-sin%20fabricar%20ni%20probar-orange)
![Meshtastic](https://img.shields.io/badge/Meshtastic-compila,%20sin%20probar-yellow)
![KiCad](https://img.shields.io/badge/KiCad-10-314CB0?logo=kicad&logoColor=white)
![PCB](https://img.shields.io/badge/PCB-4%20capas%20·%2018×33%20mm-2ea44f)
[![Licencia](https://img.shields.io/badge/licencia-CERN--OHL--S--2.0-blue)](LICENSE)

<img src="docs/hero.png" alt="Render de la placa PM-nRF54L15 vista por los dos extremos" width="100%">

[Variantes](#-elige-variante) · [Pinout](#-pinout) · [Fabricarla](#-fabricarla) · [Grabarla](#-grabarla) · [Qué falta](#-qué-falta)

</div>

> [!WARNING]
> Es un diseño **sin fabricar ni probar**. Los esquemas y las placas pasan ERC y DRC sin errores, pero nadie ha montado una todavía. Si pides placas, empieza por pocas.

## ✨ Qué ofrece

- 🔌 **Mismo hueco que el Pro Micro nRF52840** (nice!nano, SuperMini): filas a 15,24 mm y las funciones de la variante `nrf52_promicro_diy_tcxo`, la de las placas [fakeTec](https://github.com/sqtactical/FakeTec_2.4G).
- 🧠 **nRF54L15** en un módulo Ebyte E73, o **nRF54LM20A** (nRF54L20), en módulo o con el chip desnudo.
- 📶 **Antena integrada o IPEX**: según el módulo E73 que montes, o con una resistencia en la [rev F](nrf54lm20a-chip/README.md#elegir-antena-cerámica-o-ipex).
- ⚡ **USB‑C empotrado** en la placa, como en los Pro Micro.
- 🔋 **Carga LiPo** a 100 mA, o a unos 470 mA uniendo un puente (baterías de 500 mAh o más y USB de 1 A). También hay [versiones sin cargador](#-elige-variante).
- 🛠️ **Pensadas para grabarse por USB**: en las del nRF54L15, un segundo chip hace de programador SWD y de puerto serie.
- 🚀 **[MaxMicro](#-maxmicro-carga-de-hasta-2-a)**: versiones con carga de hasta 2 A.
- 📻 **[Nodo con LR2021](#-nodo-con-lr2021-radio-incluida)**: con la radio LoRa ya soldada por debajo.
- 📏 **Cara inferior plana**, sin componentes, salvo en las MaxMicro y en el nodo con LR2021.

## 🔀 Elige variante

| Placa | Chip | USB | Firmware de Meshtastic | Piezas | Sin cargador |
|---|---|---|---|---|---|
| ⭐ [**Rev D**](ch32v203/) | nRF54L15, módulo E73 | CH32V203 | Compila, sin probar | 30 | [D-NC](ch32v203-sin-cargador/), 24 |
| [**Rev C.2**](stm32c071/) | nRF54L15, módulo E73 | STM32C071 | Compila, sin probar | 29 | [C.2-NC](stm32c071-sin-cargador/), 23 |
| [**Rev E**](nrf54lm20a/) | nRF54LM20A, módulo Minew | Nativo | Compila, sin probar | 27 | [E-NC](nrf54lm20a-sin-cargador/), 21 |
| [**Rev F**](nrf54lm20a-chip/) | nRF54LM20A, chip desnudo | Nativo | Compila, sin probar | 48 | [F-NC](nrf54lm20a-chip-sin-cargador/), 42 |
| [**Rev G**](e80-lr2021/), con radio LR2021 | nRF54L15, módulo E73 | CH32V203 | Compila, sin probar | 36 | No hay |

**Si dudas, usa la rev D.** Si no tienes placa base y quieres la radio incluida, mira la [rev G](#-nodo-con-lr2021-radio-incluida), que **no se pincha en un zócalo de Pro Micro**.

Las versiones sin cargador tienen los mismos pines y el mismo firmware: B+ y B- siguen alimentando la placa, pero **el USB no carga la batería**.

### ⚡ MaxMicro: carga de hasta 2 A

<img src="maxmicro-ch32v203/docs/caras.png" alt="Las dos caras de la MaxMicro rev D, con el cargador por debajo" width="70%">

Las mismas placas con un cargador conmutado en la cara inferior: **0,5 A de fábrica, y 1 A o 2 A con un puente**. No cambian el tamaño, los pines ni el firmware.

| Placa | Base | Chip | Piezas |
|---|---|---|---|
| [**MaxMicro D**](maxmicro-ch32v203/) | [Rev D](ch32v203/) | nRF54L15 y CH32V203 | 36 |
| [**MaxMicro C.2**](maxmicro-stm32c071/) | [Rev C.2](stm32c071/) | nRF54L15 y STM32C071 | 35 |
| [**MaxMicro E**](maxmicro-nrf54lm20a/) | [Rev E](nrf54lm20a/) | nRF54LM20A en módulo | 33 |
| [**MaxMicro F**](maxmicro-nrf54lm20a-chip/) | [Rev F](nrf54lm20a-chip/) | nRF54LM20A, chip desnudo | 54 |

A cambio, llevan piezas **por las dos caras** y sobresalen entre 1 y 1,5 mm por debajo. A 2 A hacen falta una batería de 2000 mAh o más y un cargador USB de 3 A.

### 📻 Nodo con LR2021: radio incluida

<img src="e80-lr2021/docs/caras.png" alt="Las dos caras de la rev G, con el módulo LR2021 por debajo" width="70%">

La [**rev G**](e80-lr2021/) es la rev D con un módulo **Ebyte E80 (LR2021)** soldado en la cara inferior: 868/915 MHz y 2,4 GHz en 18 × 33 mm. Son 36 piezas y su [firmware](firmware/README.md) compila, sin probar.

| | Rev D | Rev G |
|---|---|---|
| Radio LoRa | En la placa base | **En la propia placa**, con un IPEX por banda |
| Conexión | Agujeros de Pro Micro | Pads arriba, para soldar cables |
| Placa base de Pro Micro | Compatible | **No compatible** |
| Lectura de batería | Divisor de la placa base | Divisor propio |
| Montaje | Una cara | Dos caras; sobresale unos 3 mm por debajo |

Los pads dan batería, 3,3 V, GPS, I2C, serie, botón y SWD ([pinout](e80-lr2021/README.md#pads-usb-arriba-componentes-a-la-vista)). El módulo E80 hay que comprarlo aparte y falta confirmar su conmutador de antena: lee [qué comprobar antes de pedirla](e80-lr2021/README.md#comprobar-antes-de-pedir).

### 🔌 Con segundo chip USB: nRF54L15

<img src="docs/variantes.png" alt="Las dos variantes, CH32V203 y STM32C071" width="100%">

El nRF54L15 no tiene USB, así que hace falta un segundo chip. Eso es lo que cambia entre las dos:

| | ⭐ [**CH32V203**](ch32v203/) | [**STM32C071**](stm32c071/) |
|---|---|---|
| Revisión | D | C.2 |
| Firmware del chip USB | **Ya existe**: [DAPLink](https://github.com/XIVN1987/DAPLink) | [Propio](stm32c071/firmware/README.md), sin probar en placa |
| Precio del chip¹ | **0,72 $** | 2,91 $ |
| Con batería | **Apagado y aislado del nRF** | Su firmware lo apaga |
| Lectura de batería | Divisor de la placa base (pin 031) | Pin 031 y divisor propio en la placa |
| Piezas a montar | 30 | **29** |
| Primera grabación del chip USB | Puente `BOOT` + USB | USB directo, con la memoria vacía |

¹ Precio unitario en JLCPCB el 25/12/2026.

El firmware de la CH32V203 ya lo usa más gente. La STM32C071 no necesita puentes para grabarse y su firmware es de este proyecto.

### 🆕 Con USB nativo: nRF54LM20A

<img src="nrf54lm20a-chip/docs/caras.png" alt="Las dos caras de la rev F, con el nRF54LM20A desnudo" width="70%">

El **nRF54LM20A** (nRF54L20) ya lleva USB, así que no hace falta un segundo chip. Hay dos placas:

| | [**Rev F, chip desnudo**](nrf54lm20a-chip/) | [**Rev E, con módulo**](nrf54lm20a/) |
|---|---|---|
| Qué lleva | nRF54LM20A-QGAA, antena cerámica o IPEX | Módulo Minew ME54BS13 |
| Radio Bluetooth | **Sin ajustar**: hay que medirla | La del módulo |
| Tamaño | 18 × 33 mm | La antena sobresale 4,2 mm |
| Dónde se compra | DigiKey, Farnell o TME; no está en LCSC | Minew; sin existencias en LCSC |

[Meshtastic y Jentastic](firmware/README.md) **compilan para las dos, sin probar**, y la primera grabación necesita una sonda SWD externa. Se apoyan en soporte aún sin integrar en Meshtastic: si quieres algo más avanzado hoy, elige una de las placas con nRF54L15.

## 📌 Pinout

<img src="ch32v203/docs/pinout.png" alt="Pinout de la variante CH32V203" width="100%">

El recuadro de color es el nombre en el Pro Micro nRF52840 (`006` = P0.06, `104` = P1.04). Debajo de cada función está el pin real del nRF54L15.

Por fuera todas las variantes son iguales, salvo el [nodo con LR2021](e80-lr2021/README.md). Los pines internos de las rev E y F están en su propio README. Por dentro, entre las dos del nRF54L15 cambian estos pines, así que **cada una necesita su propia compilación**:

| Señal | CH32V203 | STM32C071 |
|---|---|---|
| Batería (pin 031) | P1.13 / AIN6 | P1.14 / AIN7 |
| BUSY (pin 029) | P1.12 | P1.13 |
| Consola, TX del nRF | P1.04 | P1.12 |
| Consola, RX del nRF | P1.14 | P1.11 |

<details>
<summary><b>Diferencias con un Pro Micro nRF52840</b></summary>

- Faltan los 3 pads centrales (101, 102 y 107): ese sitio lo ocupan el módulo o el chip. Afecta a la pantalla E‑ink y al encoder de algunas placas.
- VCC está siempre encendido. En el original se puede cortar con P0.13.
- RAW admite 5,5 V como máximo, y ningún pin de señal admite 5 V.

</details>

## 🧩 Cómo funciona

En las rev D, C.2 y G. En las D y C.2 la radio va en la placa base; en la G, en la propia placa. En las E y F el USB va directo al nRF54LM20A.

```mermaid
flowchart LR
    USB[USB-C] --> CHIP["Chip USB<br>CH32V203 o STM32C071"]
    CHIP -- SWD --> NRF[nRF54L15]
    CHIP -- Serie --> NRF
    USB --> CHG[Cargador MCP73831] --> BAT[(LiPo)]
    USB --> REG[Regulador 3,3 V]
    BAT --> REG --> NRF
    NRF -- SPI --> RADIO[Radio LoRa]
    NRF --> GPS[GPS, I2C y botón]
```

## 🏭 Fabricarla

Cada variante tiene su carpeta `fabricacion/`:

| Archivo | Para qué |
|---|---|
| `gerbers.zip` | La placa: 4 capas, 1,6 mm |
| `BOM.csv` y `CPL.csv` | El montaje, con referencias LCSC |
| `esquema.pdf` | Ver el esquema sin KiCad |

¿Usas EasyEDA Pro? Importa `easyeda/importar-en-easyeda.zip` como proyecto de KiCad.

> [!IMPORTANT]
> - Rev D, C.2 y G: el módulo E73 hay que reservarlo antes en JLCPCB con «Pre-order».
> - Rev G: el E80 no tiene existencias en JLCPCB. Cómpralo aparte y suéldalo tú.
> - Rev E y F: el módulo Minew o el nRF54LM20A hay que comprarlos aparte y enviarlos al montador.
> - Rev F: la radio está sin ajustar. Lee su [aviso](nrf54lm20a-chip/README.md) antes de pedirla.
> - Revisa las rotaciones en la previsualización del montaje.
> - Imprime la placa a escala 1:1 y compárala con tu módulo y tu Pro Micro.
> - El plano del conector USB recomienda placa de 0,8 mm; aquí se usa 1,6 mm. Pide una muestra.

## 💾 Grabarla

Con la variante CH32V203:

1. **Chip USB, una sola vez.** Une el puente `BOOT`, conecta el USB y graba [DAPLink](https://github.com/XIVN1987/DAPLink) con WCHISPTool.
2. **nRF54L15 virgen.** Por el mismo USB, con [pyOCD](https://github.com/pyocd/pyOCD), se graba el [firmware de esta placa](firmware/), que ya incluye el cargador de arranque.
3. **A partir de ahí**, por puerto serie o Bluetooth.

Los pasos completos y los riesgos conocidos están en el [README de la variante](ch32v203/README.md#programación).

La rev G se graba igual que la CH32V203, con su propio firmware (`promicro_nrf54l15_e80`).

La variante STM32C071 también se graba igual, pero primero hay que ponerle [su firmware](stm32c071/firmware/README.md#grabarlo). Las rev E y F necesitan una **sonda SWD externa** la primera vez; después se actualizan por USB ([pasos](firmware/README.md#nrf54lm20a-rev-e-y-f)).

## 🚧 Qué falta

- [x] Esquema y placa de las cuatro variantes, con y sin cargador
- [x] MaxMicro: las cuatro, con cargador de hasta 2 A
- [x] Rev G, el nodo con LR2021: esquema y placa
- [x] Gerbers, BOM y CPL
- [x] Variante de [Meshtastic y Jentastic](firmware/) para las rev D, C.2 y G: compila
- [x] Cargador de arranque para las rev D, C.2 y G: compila
- [x] [Firmware del STM32C071](stm32c071/firmware/README.md): pasa las pruebas en un simulador
- [x] Meshtastic, Jentastic y cargador de arranque para las rev E y F: compilan
- [ ] Fabricar y probar la primera placa, y el firmware en ella
- [ ] Medir la carga, el calor y el ruido de las MaxMicro
- [ ] Confirmar el conmutador de antena del E80 en la rev G
- [ ] Ajustar la RF de la rev F con un analizador
- [ ] Portar OxiMesh ([plan](firmware/oximesh-plan.md))

## 📁 Carpetas

```text
ch32v203/    Variante recomendada (rev D)
stm32c071/   Variante con STM32 (rev C.2)
nrf54lm20a-chip/   nRF54LM20A desnudo, USB nativo (rev F)
nrf54lm20a/   nRF54LM20A en módulo Minew, USB nativo (rev E)
*-sin-cargador/   Las mismas, sin cargador de batería
maxmicro-*/   Las mismas, con cargador de hasta 2 A por debajo
e80-lr2021/   Rev D con radio LR2021 por debajo y pads en vez de agujeros (rev G)
  ├─ hardware/      Proyecto de KiCad 10
  ├─ fabricacion/   Gerbers, BOM, CPL y esquema en PDF
  ├─ easyeda/       Archivo para importar en EasyEDA Pro
  ├─ docs/          Imágenes
  └─ tools/         Scripts que generan el esquema y la placa
firmware/    Parches de Meshtastic, Jentastic y el cargador de arranque
```

## 📄 Licencia

Copyright © 2026 sqtactical. Este diseño se publica bajo la licencia [CERN-OHL-S-2.0](LICENSE). Los parches de `firmware/` siguen la [licencia de cada proyecto](firmware/README.md#licencia).

Puedes usarlo, fabricarlo, modificarlo y venderlo. Si distribuyes placas o una versión modificada, tienes que publicar el diseño completo con la misma licencia y conservar estos avisos. Se ofrece **sin ninguna garantía**.

Origen del diseño: <https://github.com/sqtactical/PM-nRF54L15>

<sub>Los renders usan modelos simplificados del módulo, del conector USB y de algunos chips. El color negro es solo una propuesta. Proyecto independiente, sin relación con Meshtastic, Nordic, Ebyte ni Minew.</sub>
