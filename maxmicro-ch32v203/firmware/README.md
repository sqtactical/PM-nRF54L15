# DAPLink con el oscilador Y1

[English](README.en.md)

[DAPLink de XIVN1987](https://github.com/XIVN1987/DAPLink) (commit `2614f93`) compilado para que el CH32V203 de la MaxMicro D use su oscilador de 8 MHz. **Solo para esa placa y su `-5V`**: las demás no llevan Y1.

**Sin probar en una placa real.**

| Archivo | Qué es |
|---|---|
| `DAPLink-MaxMicro-D-Y1.bin` / `.hex` | Lo que se graba en el CH32 con WCHISPTool |
| `reloj_y1.c` | Arranque del reloj: Y1 a 144 MHz, o el reloj interno si Y1 no responde |
| `interrupciones.S`, `gcc_estandar.h` | Sustituyen las extensiones del compilador de WCH |
| `compilar.ps1` | Lo compila todo sin modificar DAPLink |
| `tools/simular.js` | Simulador para probar el arranque y el USB |

## Compilar

Con el compilador RISC-V de PlatformIO (`toolchain-riscv32-esp`):

```powershell
git clone https://github.com/XIVN1987/DAPLink
powershell -ExecutionPolicy Bypass -File compilar.ps1 -DAPLink DAPLink
```

## Qué se ha comprobado en el simulador

```powershell
node tools\simular.js DAPLink-MaxMicro-D-Y1.bin hse
```

Con Y1 funcionando (`hse`), con Y1 tardando 3 ms (`tarde`) y sin Y1 (`nohse`):

- arranca a 144 MHz, con 48 MHz para el USB;
- el ordenador lo identifica como `XV-Link CMSIS-DAP` y contesta a una orden CMSIS-DAP;
- las interrupciones no alteran ningún registro.

El simulador es nuestro y solo imita lo que usa este programa. No comprueba el puerto serie, la programación por SWD ni el comportamiento eléctrico de Y1.

## Licencias

DAPLink es MIT ([licencia](LICENSE-DAPLink.txt)). Las bibliotecas de WCH que incluye son Apache-2.0. Nuestros archivos de esta carpeta son MIT.
