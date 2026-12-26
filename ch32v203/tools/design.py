"""Datos del diseno: unica fuente para esquema y PCB."""
import os
NAME = "promicro_nrf54"
VER = "2.0"   # ver VERSIONES.md: el primer numero cambia si cambia lo que hace algun pin
V5 = os.environ.get("PM_5V") == "1"   # variante -5V: el pin RAW pasa a ser la salida de 5 V
L2 = __import__("os").environ.get("PM_2L") == "1"   # version de 2 capas
REV = "D" + ("-5V" if V5 else "") + ("-2L" if L2 else "")
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hardware"))
KSYM = r"C:\Program Files\KiCad\10.0\share\kicad\symbols"
KFP = r"C:\Program Files\KiCad\10.0\share\kicad\footprints"
LIB = "promicro_nrf54"

# Modulo E73 (S1F / S1FX / 54LP / 54LX: mismo pinout)
E73 = {1: "P1.09", 2: "P1.10", 3: "P1.11/AIN4", 4: "P1.12/AIN5", 5: "P1.13/AIN6", 6: "P1.14/AIN7",
       7: "P1.04/AIN0", 8: "P1.02/NFC1", 9: "VDD", 10: "GND", 11: "SWCLK", 12: "SWDIO",
       13: "P1.03/NFC2", 14: "P1.06/AIN2", 15: "P1.05/AIN1", 16: "P1.07/AIN3", 17: "P1.08",
       18: "P2.00", 19: "nRESET", 20: "P2.01", 21: "P2.02", 22: "P2.03", 23: "P2.06", 24: "P2.08",
       25: "P2.10", 26: "P0.01", 27: "P2.04", 28: "P2.05", 29: "P0.00", 30: "GND", 31: "GND",
       32: "P0.02", 33: "P0.04", 34: "P0.03", 35: "P2.09", 36: "P2.07",
       37: "GND", 38: "GND", 39: "GND", 40: "GND"}

# Conector Pro Micro nRF52840 (nice!nano / SuperMini), funciones de Meshtastic nrf52_promicro_diy_tcxo.
# "006" = P0.06 del nRF52840. 1-12 izquierda (USB arriba, vista superior), 13-24 derecha, de arriba abajo
HDR = {1: ("006/SER2_RX", "SER2_RX"), 2: ("008/SER2_TX", "SER2_TX"), 3: ("GND", "GND"), 4: ("GND", "GND"),
       5: ("017/RXEN", "LORA_RXEN"), 6: ("020/GPS_TX", "GPS_TX"), 7: ("022/GPS_RX", "GPS_RX"), 8: ("024/GPS_EN", "GPS_EN"),
       9: ("100/BUTTON", "BUTTON"), 10: ("011/SCL", "I2C_SCL"), 11: ("104/SDA", "I2C_SDA"), 12: ("106/IO", "IO_106"),
       13: ("5V", "VSYS") if V5 else ("RAW", "VBAT"), 14: ("GND", "GND"), 15: ("RST", "NRF_RST"), 16: ("VCC", "+3V3"),
       17: ("031/BATT", "BATT_ADC"), 18: ("029/BUSY", "LORA_BUSY"), 19: ("002/MISO", "LORA_MISO"), 20: ("115/MOSI", "LORA_MOSI"),
       21: ("113/CS", "LORA_CS"), 22: ("111/SCK", "LORA_SCK"), 23: ("010/DIO1", "LORA_DIO1"), 24: ("009/LRST", "LORA_RST")}
R4 = "Resistor_SMD:R_0402_1005Metric"
C4 = "Capacitor_SMD:C_0402_1005Metric"
C6 = "Capacitor_SMD:C_0603_1608Metric"
L4 = "LED_SMD:LED_0402_1005Metric"
S5 = "Package_TO_SOT_SMD:SOT-23-5"
TP = "TestPoint:TestPoint_Pad_D1.0mm"

def two(ref, sym, val, fp, a, b, sch, pcb, mpn=""):
    return dict(ref=ref, sym=sym, val=val, fp=fp, nets={"1": a, "2": b}, sch=sch, pcb=pcb, mpn=mpn)

# pcb = (x, y, rotacion, cara) en mm desde la esquina superior izquierda; USB arriba
COMPS = [
 dict(ref="U1", sym=LIB + ":E73_nRF54L15", val="E73-2G4M54LP(15)", fp=LIB + ":E73_nRF54L15",
      mpn="E73-2G4M54LP(15) / E73-2G4M08S1FX", sch=(105, 65), pcb=(9, 27.0, 180, "F"),
      # Radio en SPIM00 (P2.01/02/04); DIO1 y boton en P1/P0 (P2 no tiene GPIOTE); I2C en TWIM30 (P0); BATT_ADC en AIN6
      nets={"1": "LORA_DIO1", "2": "LORA_CS", "4": "LORA_BUSY", "5": "BATT_ADC", "6": "NRF_RXD", "7": "NRF_TXD",
            "9": "+3V3", "10": "GND", "11": "NRF_SWCLK", "12": "NRF_SWDIO", "14": "SER2_TX", "15": "SER2_RX",
            "16": "GPS_TX", "17": "GPS_RX", "18": "LED_USER", "19": "NRF_RST", "20": "LORA_SCK", "21": "LORA_MOSI",
            "22": "LORA_RXEN", "24": "GPS_EN", "26": "BUTTON", "27": "LORA_MISO", "29": "IO_106", "30": "GND", "31": "GND",
            "33": "I2C_SCL", "34": "I2C_SDA", "36": "LORA_RST", "37": "GND", "38": "GND", "39": "GND", "40": "GND"}), dict(ref="J2", sym=LIB + ":ProMicro_Header", val="ProMicro 2x12", fp=LIB + ":ProMicro_Header",
      mpn="2x tira 1x12 2.54mm", sch=(190, 65), pcb=(9, 0, 0, "F"), nets={str(k): v[1] for k, v in HDR.items()}),
 # Sonda CMSIS-DAP + puerto serie (firmware DAPLink de XIVN1987): PA0 SWDIO, PA1 SWCLK, PA2 TXD, PA3 RXD, PA4 nRESET. Solo se alimenta del USB
 dict(ref="U2", sym="MCU_WCH_RiscV:CH32V203GxUx", val="CH32V203G6U6", fp=LIB + ":QFN-28_4x4_LCSC",
      mpn="CH32V203G6U6", sch=(105, 172), pcb=(9.4, 13.75, 0, "F"),
      nets={"1": "BOOT0", "5": "VUSB_3V3", "6": "DAP_SWDIO", "7": "DAP_SWCLK", "8": "DAP_TXD", "9": "DAP_RXD", "10": "DAP_RST",
            "16": "GND", "17": "VUSB_3V3", "19": "USB_DM", "20": "USB_DP", "29": "GND"}),
 # Aisla el CH32 del nRF cuando no hay USB (VDD=0: abierto)
 dict(ref="U6", sym=LIB + ":TMUX1511_RSV", val="TMUX1511RSVR", fp=LIB + ":UQFN-16_LCSC", mpn="TMUX1511RSVR", sch=(190, 178), pcb=(9.05, 17.95, 0, "F"),
      nets={"1": "VUSB_3V3", "4": "VUSB_3V3", "11": "VUSB_3V3", "15": "VUSB_3V3", "16": "VUSB_3V3", "8": "GND",
            "2": "DAP_SWDIO", "3": "NRF_SWDIO", "5": "DAP_SWCLK", "6": "NRF_SWCLK", "10": "DAP_TXD", "9": "NRF_RXD", "14": "DAP_RXD", "13": "NRF_TXD"}),
 dict(ref="Q1", sym=LIB + ":NMOS_GSD", val="DMG1012T", fp=LIB + ":SOT-523_LCSC", mpn="DMG1012T-7", sch=(130, 235), pcb=(5.55, 15.0, 0, "F"),
      nets={"1": "VUSB_3V3", "2": "DAP_RST", "3": "NRF_RST"}),
 dict(ref="U7", sym="Regulator_Linear:TLV75533PDRV", val="TLV75533PDRV", fp="Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm", mpn="TLV75533PDRVR",
      sch=(340, 200), pcb=(5.8, 17.7, 180, "F"), nets={"6": "VBUS", "4": "VBUS", "3": "GND", "7": "GND", "1": "VUSB_3V3"}), dict(ref="J1", sym="Connector:USB_C_Receptacle_USB2.0_16P", val="USB-C", fp=LIB + ":USB_C_MidMount_CB1.6",
      mpn="SHOU HAN TYPE-C 16P CB1.6 073 (LCSC C2906290) / GCT USB4510-03-1-A", sch=(35, 60), pcb=(9, 4.2, 180, "F"),
      nets={**{p: "GND" for p in ("A1", "A12", "B1", "B12", "SH")}, **{p: "VBUS" for p in ("A4", "A9", "B4", "B9")},
            "A5": "CC1", "B5": "CC2", "A6": "USB_DP", "B6": "USB_DP", "A7": "USB_DM", "B7": "USB_DM"}),
 dict(ref="U5", sym="Power_Protection:USBLC6-2P6", val="USBLC6-2P6", fp=LIB + ":SOT-666_LCSC", mpn="USBLC6-2P6",
      sch=(35, 110), pcb=(8.75, 9.4, 270, "F"),
      nets={"1": "USB_DP", "6": "USB_DP", "3": "USB_DM", "4": "USB_DM", "2": "GND", "5": "VBUS"}),
 dict(ref="U3", sym="Regulator_Linear:TLV75533PDRV", val="TLV75533PDRV", fp="Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm", mpn="TLV75533PDRVR",
      sch=(250, 60), pcb=(13.4, 11.2, 0, "F"), nets={"6": "VSYS", "4": "VSYS", "3": "GND", "7": "GND", "1": "+3V3"}),
 dict(ref="U4", sym=LIB + ":MCP73831_DFN8", val="MCP73831-2-MC", fp=LIB + ":DFN-8_3x2_LCSC", mpn="MCP73831T-2ACI/MC",
      sch=(250, 110), pcb=(4.4, 10.4, 270, "F"), nets={"1": "VBUS", "2": "VBUS", "3": "VBAT", "4": "VBAT", "5": "CHG_STAT", "6": "GND", "8": "PROG", "9": "GND"}),
 # K=1, A=2
 two("D1", "Device:D_Schottky", "RB168MM-40", "Diode_SMD:D_SOD-123", "VSYS", "VBUS", (300, 60), (13.4, 8.68, 180, "F"), "RB168MM-40TR (SOD-123FL, baja fuga)"),
 two("D2", "Device:D_Schottky", "RB160MM-30", "Diode_SMD:D_SOD-123", "VSYS", "VBAT", (300, 80), (13.4, 18.0, 180, "F"), "RB160MM-30TR (SOD-123FL)"),
 two("R1", "Device:R", "5.1k", R4, "CC1", "GND", (75, 105), (10.45, 8.9, 270, "F")),
 two("R2", "Device:R", "5.1k", R4, "CC2", "GND", (90, 105), (7.075, 8.9, 270, "F")),
 two("R3", "Device:R", "10k", R4, "BOOT0", "GND", (35, 185), (3.4, 17.4, 0, "F")),
 two("JP2", "Jumper:SolderJumper_2_Open", "BOOT", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "BOOT0", "VUSB_3V3", (35, 145), (10.9, 20.0, 0, "B"), "(puente para grabar el CH32)"),
 two("R5", "Device:R", "10k", R4, "PROG", "GND", (290, 110), (5.95, 13.0, 90, "F")),
 two("R10", "Device:R", "2.7k", R4, "PROG", "PROG_470", (320, 110), (3.4, 13.85, 0, "F")),
 two("JP1", "Jumper:SolderJumper_2_Open", "470mA", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "PROG_470", "GND", (350, 110), (4.8, 17.95, 0, "B"), "(puente de soldadura)"),
 two("R6", "Device:R", "1k", R4, "LED_USER", "LED_USER_A", (165, 145), (3.4, 18.8, 0, "F")),
 two("R7", "Device:R", "1k", R4, "VBUS", "LED_CHG_A", (215, 145), (3.4, 16.05, 180, "F")),
 # LED: K=1, A=2
 two("LED1", "Device:LED", "Verde", L4, "GND", "LED_USER_A", (165, 185), (3.4, 19.9, 0, "F"), "LED 0402 verde"),
 two("LED2", "Device:LED", "Rojo", L4, "CHG_STAT", "LED_CHG_A", (215, 185), (3.4, 14.95, 0, "F"), "LED 0402 rojo"),
 two("C1", "Device:C", "4.7u", C6, "VBUS", "GND", (260, 150), (4.0, 8.25, 0, "F"), "X5R 10V"),
 two("C2", "Device:C", "4.7u", C6, "VSYS", "GND", (275, 150), (13.9, 13.3, 180, "F"), "X5R 10V"),
 two("C3", "Device:C", "10u", C6, "+3V3", "GND", (290, 150), (13.9, 14.9, 0, "F"), "X5R 10V"),
 two("C4", "Device:C", "4.7u", C6, "VBAT", "GND", (305, 150), (3.9, 12.5, 0, "F"), "X5R 10V"),
 two("C5", "Device:C", "10u", C6, "+3V3", "GND", (320, 150), (14.0, 20.0, 180, "F"), "X5R 10V"),
 two("C6", "Device:C", "100n", C4, "+3V3", "GND", (260, 190), (11.6, 20.35, 180, "F")),
 two("C7", "Device:C", "100n", C4, "VUSB_3V3", "GND", (275, 190), (10.9, 10.6, 0, "F")),
 two("C10", "Device:C", "1u", C4, "VUSB_3V3", "GND", (365, 150), (7.55, 19.95, 0, "F"), "X5R"),
 two("C11", "Device:C", "100n", C4, "VUSB_3V3", "GND", (320, 190), (13.1, 16.25, 0, "F")),
 two("C8", "Device:C", "100n", C4, "NRF_RST", "GND", (290, 190), (5.6, 19.9, 180, "F")),
]
for i, (ref, net, x, y) in enumerate([("TP1", "NRF_SWDIO", 4.8, 21.6), ("TP2", "NRF_SWCLK", 6.9, 21.6)]):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val=net, fp=TP, mpn="(pad)", sch=(170 + 15 * i, 235),
                      pcb=(x, y, 0, "B"), nets={"1": net}))
for ref, net, x, sx in (("J3", "VBAT", 16.62, 255), ("J4", "GND", 1.38, 270)):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val="BAT+" if net == "VBAT" else "BAT-",
                      fp=LIB + ":BatHole", mpn="(agujero)", sch=(sx, 235), pcb=(x, 1.25, 0, "F"), nets={"1": net}))
# Referencias LCSC para el montaje
LCSC = {"U1": "C54582385", "U2": "C5142280", "U6": "C2673275", "U7": "C2861750", "Q1": "C20512", "C10": "C52923", "C11": "C1525", "U3": "C2861750", "U4": "C411870", "U5": "C15999", "D1": "C509936", "D2": "C323857",
        "J1": "C2906290", "LED1": "C965793", "LED2": "C25503345", "R1": "C25905", "R2": "C25905", "R10": "C25885", "R3": "C25744",
        "R5": "C25744", "R6": "C11702", "R7": "C11702", "C1": "C19666", "C2": "C19666", "C4": "C19666",
        "C3": "C19702", "C5": "C19702", "C6": "C1525", "C7": "C1525", "C8": "C1525"}
EASY = os.environ.get("EASY") == "1"   # variante para importar en EasyEDA: sin PWR_FLAG ni redes "unconnected-"
