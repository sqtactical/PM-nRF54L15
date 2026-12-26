"""Datos del diseno: unica fuente para esquema y PCB."""
import os
NAME = "promicro_nrf54"
VER = "2.1"   # ver VERSIONES.md: el primer numero cambia si cambia lo que hace algun pin
V5 = os.environ.get("PM_5V") == "1"   # variante -5V: el pin RAW pasa a ser la salida de 5 V
REV = "MaxMicro D" + ("-5V" if V5 else "")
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
# MaxMicro: toda la potencia va en la cara inferior. El ETA6003 carga desde VBUS; el sistema sigue saliendo de VSYS (D1 desde USB, D2 desde bateria),
# asi que su salida SYS solo alimenta el camino de carga y RAW se comporta igual que en las demas versiones.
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
      mpn="CH32V203G6U6", sch=(105, 172), pcb=(12.75, 13.75, 0, "F"),
      nets={"1": "BOOT0", "2": "CLK_8M", "5": "VUSB_3V3", "6": "DAP_SWDIO", "7": "DAP_SWCLK", "8": "DAP_TXD", "9": "DAP_RXD", "10": "DAP_RST",
            "16": "GND", "17": "VUSB_3V3", "19": "USB_DM", "20": "USB_DP", "29": "GND"}),
 # Aisla el CH32 del nRF cuando no hay USB (VDD=0: abierto)
 dict(ref="U6", sym=LIB + ":TMUX1511_RSV", val="TMUX1511RSVR", fp=LIB + ":UQFN-16_LCSC", mpn="TMUX1511RSVR", sch=(190, 178), pcb=(9.05, 17.95, 0, "F"),
      nets={"1": "VUSB_3V3", "4": "VUSB_3V3", "11": "VUSB_3V3", "15": "VUSB_3V3", "16": "VUSB_3V3", "8": "GND",
            "2": "DAP_SWDIO", "3": "NRF_SWDIO", "5": "DAP_SWCLK", "6": "NRF_SWCLK", "10": "DAP_TXD", "9": "NRF_RXD", "14": "DAP_RXD", "13": "NRF_TXD"}),
 dict(ref="Q1", sym=LIB + ":NMOS_GSD", val="DMG1012T", fp=LIB + ":SOT-523_LCSC", mpn="DMG1012T-7", sch=(130, 235), pcb=(5.55, 15.0, 0, "F"),
      nets={"1": "VUSB_3V3", "2": "DAP_RST", "3": "NRF_RST"}),
 dict(ref="U7", sym="Regulator_Linear:TLV75533PDRV", val="TLV75533PDRV", fp="Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm", mpn="TLV75533PDRVR",
      sch=(60, 235), pcb=(5.8, 17.7, 180, "F"), nets={"6": "VBUS", "4": "VBUS", "3": "GND", "7": "GND", "1": "VUSB_3V3"}), dict(ref="J1", sym="Connector:USB_C_Receptacle_USB2.0_16P", val="USB-C", fp=LIB + ":USB_C_MidMount_CB1.6",
      mpn="SHOU HAN TYPE-C 16P CB1.6 073 (LCSC C2906290) / GCT USB4510-03-1-A", sch=(35, 60), pcb=(9, 4.2, 180, "F"),
      nets={**{p: "GND" for p in ("A1", "A12", "B1", "B12", "SH")}, **{p: "VBUS" for p in ("A4", "A9", "B4", "B9")},
            "A5": "CC1", "B5": "CC2", "A6": "USB_DP", "B6": "USB_DP", "A7": "USB_DM", "B7": "USB_DM"}),
 dict(ref="U5", sym="Power_Protection:USBLC6-2P6", val="USBLC6-2P6", fp=LIB + ":SOT-666_LCSC", mpn="USBLC6-2P6",
      sch=(35, 110), pcb=(8.8, 10.2, 270, "F"),
      nets={"1": "USB_DP", "6": "USB_DP", "3": "USB_DM", "4": "USB_DM", "2": "GND", "5": "VBUS"}),
 dict(ref="U3", sym="Regulator_Linear:TLV75533PDRV", val="TLV75533PDRV", fp="Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm", mpn="TLV75533PDRVR",
      sch=(250, 60), pcb=(13.7, 18.45, 0, "B"), nets={"6": "VSYS", "4": "VSYS", "3": "GND", "7": "GND", "1": "+3V3"}),
 # K=1, A=2
 two("D1", "Device:D_Schottky", "RB168MM-40", "Diode_SMD:D_SOD-123", "VSYS", "VBUS", (300, 60), (13.4, 8.68, 180, "F"), "RB168MM-40TR (SOD-123FL, baja fuga)"),
 two("D2", "Device:D_Schottky", "RB160MM-30", "Diode_SMD:D_SOD-123", "VSYS", "VBAT", (300, 80), (13.4, 9.75, 180, "B"), "RB160MM-30TR (SOD-123FL)"),
 two("R1", "Device:R", "5.1k", R4, "CC1", "GND", (75, 105), (10.48, 8.9, 270, "F")),
 two("R2", "Device:R", "5.1k", R4, "CC2", "GND", (90, 105), (7.075, 8.9, 90, "F")),
 two("R3", "Device:R", "10k", R4, "BOOT0", "GND", (35, 185), (3.4, 17.4, 0, "F")),
 two("JP2", "Jumper:SolderJumper_2_Open", "BOOT", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "BOOT0", "VUSB_3V3", (35, 145), (9.9, 20.2, 0, "B"), "(puente para grabar el CH32)"),
 two("R6", "Device:R", "330", R4, "LED_USER", "LED_USER_A", (165, 145), (3.4, 18.8, 0, "F")),
 # LED: K=1, A=2
 two("LED1", "Device:LED", "Verde", L4, "GND", "LED_USER_A", (165, 185), (3.4, 19.9, 0, "F"), "LED 0402 verde"),
 two("C1", "Device:C", "22u", C6, "VBUS", "VBUS_RC", (260, 150), (3.65, 8.25, 0, "F"), "X5R 10V; con R25 amortigua el pico al enchufar el USB"),
 two("R25", "Device:R", "0.47", R4, "VBUS_RC", "GND", (245, 150), (5.6, 8.9, 270, "F"), "1%, en serie con C1"),
 two("C2", "Device:C", "4.7u", C6, "VSYS", "GND", (275, 150), (13.7, 16.3, 180, "B"), "X5R 10V"),
 two("C3", "Device:C", "10u", C6, "+3V3", "GND", (290, 150), (13.85, 20.55, 0, "B"), "X5R 6.3V"),
 two("C5", "Device:C", "10u", C6, "+3V3", "GND", (320, 150), (14.0, 20.0, 180, "F"), "X5R 6.3V"),
 two("C6", "Device:C", "100n", C4, "+3V3", "GND", (260, 190), (11.6, 20.35, 180, "F")),
 two("C7", "Device:C", "100n", C4, "VUSB_3V3", "GND", (275, 190), (13.4, 10.55, 0, "F")),
 two("C10", "Device:C", "1u", C4, "VUSB_3V3", "GND", (95, 235), (7.55, 19.95, 0, "F"), "X5R"),
 two("C11", "Device:C", "100n", C4, "VUSB_3V3", "GND", (320, 190), (13.1, 17.0, 0, "F")),
 two("C8", "Device:C", "100n", C4, "NRF_RST", "GND", (290, 190), (5.6, 19.9, 180, "F")),
 # ---- cargador conmutado, cara inferior ----
 dict(ref="U4", sym=LIB + ":ETA6003", val="ETA6003Q3Q", fp=LIB + ":QFN-16_3x3_ETA6003", mpn="ETA6003Q3Q", sch=(345, 60), pcb=(4.75, 13.2, 180, "B"),
      nets={"1": "CHG_SYS", "15": "CHG_SYS", "2": "VBUS", "3": "CHG_SW", "4": "CHG_SW", "5": "GND", "6": "GND", "7": "GND", "8": "GND", "9": "CHG_STAT",
            "10": "GND", "11": "ISET1", "12": "ISET2", "13": "CHG_2A", "14": "VBAT", "16": "VBAT", "17": "GND"}),
 two("L6", "Device:L", "1u", "Inductor_SMD:L_1008_2520Metric", "CHG_SYS", "CHG_SW", (380, 60), (11.25, 13.0, 270, "B"), "DFE252012F-1R0M=P2, Isat 4.7 A"),
 two("C4", "Device:C", "10u", "Capacitor_SMD:C_0805_2012Metric", "VBUS", "GND", (330, 110), (7.98, 13.7, 270, "B"), "X5R 25V, entrada del convertidor"),
 two("C20", "Device:C", "22u", C6, "CHG_SYS", "GND", (345, 110), (13.45, 12.9, 270, "B"), "X5R 6.3V"),
 two("C21", "Device:C", "22u", C6, "CHG_SYS", "GND", (360, 110), (15.02, 12.9, 270, "B"), "X5R 6.3V"),
 two("C22", "Device:C", "22u", C6, "VBAT", "GND", (375, 110), (7.1, 9.82, 0, "B"), "X5R 6.3V"),
 two("C23", "Device:C", "10u", C4, "CHG_SYS", "GND", (390, 110), (9.35, 11.0, 90, "B"), "X5R 6.3V, cerca de la salida del cargador"),
 two("C24", "Device:C", "1u", C4, "VBUS", "GND", (75, 260), (5.95, 17.45, 0, "B"), "X5R, entrada de U7"),
 # Oscilador de 8 MHz por debajo: el reloj interno del CH32 no cumple la precision del USB. Se apaga con el CH32
 dict(ref="Y1", sym="Oscillator:ECS-2520MV-xxx-xx", val="8MHz", fp="Oscillator:Oscillator_SMD_ECS_2520MV-xxx-xx-4Pin_2.5x2.0mm", mpn="OT25208MJBA4SL, CMOS, 1.8-3.3V, 10 ppm", sch=(190, 235), pcb=(5.0, 27.4, 90, "B"),
      nets={"1": "VUSB_3V3", "2": "GND", "3": "CLK_8M", "4": "VUSB_3V3"}),
 two("C25", "Device:C", "100n", C4, "VUSB_3V3", "GND", (220, 255), (7.1, 28.0, 90, "B"), "junto a Y1"),
 two("R21", "Device:R", "510", R4, "ISET1", "GND", (330, 150), (3.5, 8.62, 0, "B"), "1%, 2 A = 1000/R"),
 two("R22", "Device:R", "2k", R4, "ISET2", "GND", (345, 150), (3.5, 9.56, 0, "B"), "1%, 0.5 A = 1000/R"),
 two("R23", "Device:R", "2k", R4, "ISET2", "CHG_1A", (360, 150), (3.5, 10.5, 0, "B"), "1%, suma 0.5 A con JP1"),
 two("R24", "Device:R", "10k", R4, "VBUS", "CHG_2A", (375, 150), (3.5, 7.68, 0, "B"), "fuerte: USB_DET es bajo por defecto y en bajo carga a 2 A"),
 two("JP1", "Jumper:SolderJumper_2_Open", "1A", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "CHG_1A", "GND", (345, 185), (13.6, 22.9, 0, "B"), "(puente de soldadura)"),
 two("JP3", "Jumper:SolderJumper_2_Open", "2A", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "CHG_2A", "GND", (345, 205), (13.6, 25.6, 0, "B"), "(puente de soldadura)"),
 two("R7", "Device:R", "1k", R4, "VBUS", "LED_CHG_A", (390, 150), (3.4, 16.05, 180, "F")),
 # LED: K=1, A=2
 two("LED2", "Device:LED", "Rojo", L4, "CHG_STAT", "LED_CHG_A", (385, 195), (3.4, 14.95, 0, "F"), "LED 0402 rojo"),
]
for i, (ref, net, x, y) in enumerate([("TP1", "NRF_SWDIO", 4.8, 21.6), ("TP2", "NRF_SWCLK", 6.9, 21.6)]):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val=net, fp=TP, mpn="(pad)", sch=(170 + 15 * i, 235),
                      pcb=(x, y, 0, "B"), nets={"1": net}))
for ref, net, x, sx in (("J3", "VBAT", 16.62, 255), ("J4", "GND", 1.38, 270)):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val="BAT+" if net == "VBAT" else "BAT-",
                      fp=LIB + ":BatHole", mpn="(agujero)", sch=(sx, 235), pcb=(x, 1.25, 0, "F"), nets={"1": net}))
# Referencias LCSC para el montaje
LCSC = {"Y1": "C717682", "C25": "C1525", "C23": "C15525", "R25": "C2089288", "C24": "C52923", "U4": "C5455585", "L6": "C435392", "C4": "C15850", "C20": "C59461", "C21": "C59461", "C22": "C59461", "R21": "C25123", "R22": "C4109", "R23": "C4109", "R24": "C25744", "R7": "C11702", "LED2": "C25503345",
        "U1": "C54582385", "U2": "C5142280", "U6": "C2673275", "U7": "C2861750", "Q1": "C20512", "C10": "C52923", "C11": "C1525", "U3": "C2861750", "U5": "C15999", "D1": "C509936", "D2": "C323857",
        "J1": "C2906290", "LED1": "C965793", "R1": "C25905", "R2": "C25905", "R3": "C25744",
        "R6": "C25104", "C1": "C86295", "C2": "C19666", 
        "C3": "C1691", "C5": "C1691", "C6": "C1525", "C7": "C1525", "C8": "C1525"}
FIXV = [["VBUS", 8.8, 9.82], ["GND", 8.8, 10.55]]
KEEP = [0, 60, 1, 61]   # el modulo lleva su propia antena
FIXED = []
def _pf(net, w, *pts): FIXED.extend([net, *a, *b, w] for a, b in zip(pts, pts[1:]))
XP, XM = 11.95, 12.35   # patas USB del chip
_pf("USB_DP", 0.15, (9.25, 6.8), (9.25, 8.25)); _pf("USB_DM", 0.15, (8.75, 6.8), (8.75, 7.7))
_pf("USB_DP", 0.15, (8.1, 7.7), (8.1, 9.0), (8.26, 9.35), (8.26, 11.45), (8.51, 11.7), (9.65, 11.7), (10.35, 11.0), (XP - 0.15, 11.0), (XP, 11.15), (XP, 11.7))
_pf("USB_DM", 0.15, (9.75, 7.7), (9.75, 8.7), (9.34, 9.1), (9.34, 11.05), (9.65, 11.05), (10.0, 10.7), (XM - 0.15, 10.7), (XM, 10.85), (XM, 11.7))
_pf("VBUS", 0.2, (8.8, 9.28), (8.8, 9.82)); _pf("GND", 0.2, (8.8, 11.12), (8.8, 10.55))
def _fixed(): return FIXED
EASY = os.environ.get("EASY") == "1"   # variante para importar en EasyEDA: sin PWR_FLAG ni redes "unconnected-"
FIXED = _fixed()
FIXED += [["VBUS", 11.4, 6.8, 11.4, 8.4, 0.6], ["GND", 10.48, 9.41, 9.95, 9.3, 0.2]]
# cruce de los pares duplicados del USB-C (A6/B6 y A7/B7)
FIXED += [["VBUS", 6.6, 6.8, 6.6, 7.4, 0.35], ["VBUS", 6.6, 7.4, 6.3, 7.85, 0.35]]
FIXED += [["USB_DM", 9.75, 6.8, 9.75, 7.7, 0.15], ["USB_DP", 8.25, 6.8, 8.25, 7.45, 0.15], ["USB_DP", 8.25, 7.45, 8.1, 7.7, 0.15]]
# Planos de potencia (red, capa, poligono): 0 = F.Cu, 1 = B.Cu, 2 = In2. Vistos desde arriba.
_bat_in = [(15.27, 7.4), (15.27, 4.55), (13.95, 4.55), (13.95, 2.9), (15.27, 2.9), (15.27, 0.75), (16.6, 0.75), (16.6, 1.95), (15.67, 2.65)]   # paso hasta B+ junto al anclaje del USB
POURS = [
 ("VBUS", 0, [(5.5, 10.0), (6.07, 9.8), (6.07, 7.55), (6.4, 7.3), (6.8, 7.3), (6.8, 7.8), (6.62, 7.95), (6.62, 9.85), (7.85, 9.95), (7.85, 11.95), (10.05, 11.95), (10.05, 13.3), (6.9, 13.3), (5.5, 12.2)]),
 ("VBUS", 1, [(5.85, 12.82), (6.9, 12.82), (6.9, 12.12), (10.0, 12.12), (10.0, 13.23), (6.95, 13.23), (6.9, 13.1), (5.85, 13.1)]),
 ("VBUS", 2, [(2.3, 6.85), (3.0, 6.85), (3.0, 7.4), (11.75, 7.4), (11.75, 9.6), (2.3, 9.6)]),   # une los VBUS de los dos lados del USB-C
 ("CHG_SW", 1, [(5.85, 13.3), (6.85, 13.3), (6.95, 13.39), (11.5, 13.39), (11.5, 14.4), (10.85, 14.4), (10.45, 14.01), (6.85, 14.01), (6.75, 14.1), (5.85, 14.1)]),
 ("CHG_SYS", 1, [(5.82, 10.95), (11.0, 10.95), (15.5, 11.12), (15.5, 12.5), (13.1, 12.5), (10.15, 12.5), (10.15, 11.97), (6.75, 11.97), (6.75, 12.6), (5.82, 12.6)]),
 ("CHG_SYS", 2, [(4.7, 10.55), (7.35, 10.55), (7.35, 11.8), (4.7, 11.8)]),
 ("VBAT", 1, [(4.36, 12.12), (4.36, 9.9), (5.65, 8.6), (11.2, 8.6), (12.3, 7.5), (12.3, 7.4)] + _bat_in + [(15.67, 8.95), (12.3, 8.95), (12.3, 10.4), (11.2, 10.4), (11.2, 10.8), (5.67, 10.8), (5.67, 12.12), (5.34, 12.12), (5.34, 11.2), (4.66, 11.2), (4.66, 12.12)]),
 ("VBAT", 2, [(13.8, 7.0), (15.27, 7.0)] + _bat_in[1:] + [(15.67, 7.65), (13.8, 7.65)]),
 ("GND", 1, [(5.36, 14.3), (5.66, 14.3), (5.66, 14.55), (7.1, 14.55), (7.1, 14.2), (9.4, 14.2), (9.4, 15.75), (6.2, 15.75), (5.36, 15.2)]),
]
# vias de potencia
CHGV = [["VBUS", 6.3, 7.85], ["VBUS", 11.4, 7.75], ["GND", 9.95, 9.3]] + [["VBUS", x, y] for x, y in ((9.14, 12.46), (9.7, 12.4), (9.14, 13.02), (9.7, 12.96))] + [["CHG_SYS", 5.0, 10.8], ["CHG_SYS", 6.25, 11.45], ["CHG_SYS", 7.05, 11.45]] \
     + [["VBAT", 14.7, 7.32], ["VBAT", 14.1, 7.32], ["VBAT", 14.3, 3.35], ["VBAT", 14.3, 4.1], ["VBAT", 14.95, 3.7]] \
     + [["GND", x, y] for x, y in ((7.25, 15.45), (8.0, 15.45), (8.95, 15.45), (4.25, 12.7), (5.25, 12.7), (4.25, 13.7), (5.25, 13.7))]
# pistas cortas en B.Cu: patas GND del cargador contra su pad central (PGND, pata 5, va aparte) y C22 a la via de U5
FIXB = [["GND", x, 14.725, x, 13.6, 0.25] for x in (5.0, 4.5, 4.0)] + [["GND", 3.225, 13.45, 4.2, 13.45, 0.25], ["GND", 7.875, 9.82, 8.45, 10.55, 0.3], ["GND", 8.45, 10.55, 8.8, 10.55, 0.3], ["CHG_SYS", 5.0, 11.675, 5.0, 10.8, 0.3], ["+3V3", 12.81, 19.1, 12.81, 20.5, 0.3]]
# resistencias de corriente junto al cargador
def _pb(net, w, *pts): FIXB.extend([net, *a, *b, w] for a, b in zip(pts, pts[1:]))
_pb("ISET2", 0.15, (3.1, 12.45), (2.99, 12.2), (2.99, 9.56)); _pb("ISET1", 0.15, (3.0, 12.95), (2.45, 12.95), (2.45, 8.87), (2.7, 8.62), (2.99, 8.62))
_pb("GND", 0.25, (4.01, 9.56), (4.01, 8.62), (4.27, 8.62), (4.6, 9.15)); _pb("CHG_1A", 0.15, (4.01, 10.5), (3.6, 10.5), (3.5, 10.4), (3.5, 6.88))
_pb("CHG_2A", 0.15, (4.0, 11.5), (3.55, 11.45)); _pb("CHG_2A", 0.15, (4.01, 7.68), (4.32, 7.68), (4.65, 7.35)); _pb("VBUS", 0.25, (2.99, 7.68), (2.55, 7.2))
FIXED += [["VBUS", 2.55, 7.2, 3.0, 7.95, 0.3]]
_pf("GND", 0.2, (7.075, 8.39), (7.1, 7.75)); _pf("CC2", 0.15, (7.25, 6.8), (7.262, 7.234), (7.62, 7.63), (7.62, 9.1), (7.31, 9.41), (7.075, 9.41))
CHGV += [["GND", 7.1, 7.75], ["CHG_2A", 3.55, 11.45], ["CHG_2A", 4.65, 7.35], ["CHG_1A", 3.5, 6.88], ["GND", 4.6, 9.15], ["VBUS", 2.55, 7.2]]
FIXB += [["USB_DM", 8.75, 7.7, 9.75, 7.7, 0.15], ["USB_DP", 8.1, 7.7, 8.1, 8.25, 0.15], ["USB_DP", 8.1, 8.25, 9.27, 8.25, 0.15]]
CHGV += [["USB_DM", 8.75, 7.7], ["USB_DM", 9.75, 7.7], ["USB_DP", 8.1, 7.7], ["USB_DP", 9.27, 8.25]]
# red amortiguadora del USB (C1 + R25) y condensador junto al cargador (C23)
FIXED += [["VBUS_RC", 4.425, 8.25, 5.6, 8.39, 0.4], ["GND", 5.6, 9.41, 4.6, 9.15, 0.4]]
FIXB += [["GND", 9.35, 10.52, 8.8, 10.55, 0.3]]
FIXB += [["VBUS", 5.47, 17.45, 4.65, 17.45, 0.3]]
# J1.A12: via fija de masa
FIXED += [["GND", 5.8, 6.8, 5.2, 7.0, 0.25]]
CHGV += [["GND", 5.2, 7.0]]
NOPOUR = [(3.6, 14.07), (5.75, 14.07), (5.75, 14.24), (5.34, 14.24), (5.34, 15.4), (5.16, 15.4), (5.16, 14.24), (3.6, 14.24)]
