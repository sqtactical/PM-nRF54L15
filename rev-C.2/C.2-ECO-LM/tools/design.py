"""Datos del diseno: unica fuente para esquema y PCB."""
import os
NAME = "promicro_nrf54"
VER = "1.0"   # ver VERSIONES.md: el primer numero cambia si cambia lo que hace algun pin
V5 = False
L2 = True    # solo existe en 2 capas
REV = "C.2-ECO-LM"   # piezas basicas y montaje economico de JLC; el modulo se suelda aparte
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
L6 = "LED_SMD:LED_0603_1608Metric"
S5 = "Package_TO_SOT_SMD:SOT-23-5"
TP = "TestPoint:TestPoint_Pad_D1.0mm"

def two(ref, sym, val, fp, a, b, sch, pcb, mpn=""):
    return dict(ref=ref, sym=sym, val=val, fp=fp, nets={"1": a, "2": b}, sch=sch, pcb=pcb, mpn=mpn)

# pcb = (x, y, rotacion, cara) en mm desde la esquina superior izquierda; USB arriba
COMPS = [
 dict(ref="U1", sym=LIB + ":E73_nRF54L15", val="E73-2G4M54LP(15)", fp=LIB + ":E73_nRF54L15",
      mpn="E73-2G4M54LP(15) / E73-2G4M08S1FX", sch=(105, 65), pcb=(9, 27.0, 180, "F"),
      # Radio en SPIM00 (P2.01/02/04); DIO1 y boton en P1/P0 (P2 no tiene GPIOTE); I2C en TWIM30 (P0); BATT_ADC en AIN7
      nets={"1": "LORA_DIO1", "2": "LORA_CS", "3": "LINK_STM2NRF", "4": "LINK_NRF2STM", "5": "LORA_BUSY", "6": "BATT_ADC", "7": "BAT_SENSE",
            "9": "+3V3", "10": "GND", "11": "NRF_SWCLK", "12": "NRF_SWDIO", "14": "SER2_TX", "15": "SER2_RX",
            "16": "GPS_TX", "17": "GPS_RX", "18": "LED_USER", "19": "NRF_RST", "20": "LORA_SCK", "21": "LORA_MOSI",
            "22": "LORA_RXEN", "24": "GPS_EN", "26": "BUTTON", "27": "LORA_MISO", "29": "IO_106", "30": "GND", "31": "GND",
            "33": "I2C_SCL", "34": "I2C_SDA", "36": "LORA_RST", "37": "GND", "38": "GND", "39": "GND", "40": "GND"}), dict(ref="J2", sym=LIB + ":ProMicro_Header", val="ProMicro 2x12", fp=LIB + ":ProMicro_Header",
      mpn="2x tira 1x12 2.54mm", sch=(190, 65), pcb=(9, 0, 0, "F"), nets={str(k): v[1] for k, v in HDR.items()}),
 dict(ref="U2", sym="MCU_ST_STM32C0:STM32C071G8Ux", val="STM32C071G8U6", fp="Package_DFN_QFN:QFN-28_4x4mm_P0.5mm",
      mpn="STM32C071G8U6", sch=(105, 172), pcb=(9.3, 13.65, 90, "F"),
      nets={"3": "+3V3", "4": "GND", "5": "STM_NRST", "6": "VBUS_DET", "8": "NRF_SWDIO", "9": "NRF_SWCLK",
            "18": "USB_DM", "19": "USB_DP", "20": "STM_SWDIO", "21": "STM_BOOT0",
            "26": "LINK_STM2NRF", "27": "LINK_NRF2STM", "28": "NRF_RST"}),
 dict(ref="J1", sym="Connector:USB_C_Receptacle_USB2.0_16P", val="USB-C", fp=LIB + ":USB_C_HRO_M12",
      mpn="HRO TYPE-C-31-M-12", sch=(35, 60), pcb=(9, 2.55, 180, "F"),
      nets={**{p: "GND" for p in ("A1", "A12", "B1", "B12", "SH")}, **{p: "VBUS" for p in ("A4", "A9", "B4", "B9")},
            "A5": "CC1", "B5": "CC2", "A6": "USB_DP", "B6": "USB_DP", "A7": "USB_DM", "B7": "USB_DM"}),
 dict(ref="U5", sym="Power_Protection:USBLC6-2P6", val="USBLC6-2P6", fp=LIB + ":SOT-666_LCSC", mpn="USBLC6-2P6",
      sch=(35, 110), pcb=(8.75, 9.4, 270, "F"),
      nets={"1": "USB_DP", "6": "USB_DP", "3": "USB_DM", "4": "USB_DM", "2": "GND", "5": "VBUS"}),
 dict(ref="U3", sym="Regulator_Linear:TLV75533PDRV", val="TLV75533PDRV", fp="Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm", mpn="TLV75533PDRVR",
      sch=(250, 60), pcb=(13.4, 11.87, 0, "F"), nets={"6": "VSYS", "4": "VSYS", "3": "GND", "7": "GND", "1": "+3V3"}),
 dict(ref="U4", sym="Battery_Management:MCP73831-2-OT", val="TP4054", fp="Package_TO_SOT_SMD:SOT-23-5", mpn="TP4054-42-SOT25R (mismas patas que MCP73831-2-OT)",
      sch=(250, 110), pcb=(4.45, 11.02, 0, "F"), nets={"1": "CHG_STAT", "2": "GND", "3": "VBAT", "4": "VBUS", "5": "PROG"}),
 # Diodo ideal doble: pasa la tension mas alta (USB o bateria). ON a GND = activo; ST (colector abierto) sin usar
 dict(ref="U8", sym=LIB + ":LM66200_DRL", val="LM66200", fp="Package_TO_SOT_SMD:SOT-583-8", mpn="LM66200DRLR", sch=(300, 70), pcb=(13.5, 9.23, 0, "F"),
      nets={"3": "VBUS", "6": "VBAT", "2": "VSYS", "7": "VSYS", "1": "GND", "5": "GND", "4": "GND"}),
 two("R1", "Device:R", "5.1k", R4, "CC1", "GND", (75, 105), (10.45, 8.9, 270, "F")),
 two("R2", "Device:R", "5.1k", R4, "CC2", "GND", (90, 105), (7.075, 8.9, 270, "F")),
 two("R3", "Device:R", "100k", R4, "VBUS", "VBUS_DET", (35, 145), (13.0, 16.8, 180, "F")),
 two("R4", "Device:R", "150k", R4, "VBUS_DET", "GND", (35, 185), (9.93, 16.86, 0, "F")),
 two("R5", "Device:R", "10k", R4, "PROG", "GND", (290, 110), (6.05, 14.2, 90, "F")),
 two("R10", "Device:R", "3.3k", R4, "PROG", "PROG_400", (320, 110), (3.6, 14.65, 0, "F")),
 two("JP1", "Jumper:SolderJumper_2_Open", "400mA", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "PROG_400", "GND", (350, 110), (4.8, 17.95, 0, "B"), "(puente de soldadura)"),
 two("R6", "Device:R", "10k", R4, "LED_USER", "LED_USER_A", (165, 145), (3.6, 18.2, 0, "F")),
 two("R7", "Device:R", "1k", R4, "VBUS", "LED_CHG_A", (215, 145), (3.6, 17.24, 180, "F")),
 two("R8", "Device:R", "1M", R4, "VBAT", "BAT_SENSE", (240, 150), (7.6, 18.3, 0, "F")),
 two("R9", "Device:R", "1M", R4, "BAT_SENSE", "GND", (240, 190), (9.6, 18.3, 0, "F")),
 # LED: K=1, A=2
 two("LED1", "Device:LED", "Blanco", L6, "GND", "LED_USER_A", (165, 185), (3.75, 19.5, 0, "F"), "LED 0603 blanco KT-0603W"),
 two("LED2", "Device:LED", "Rojo", L6, "CHG_STAT", "LED_CHG_A", (215, 185), (3.75, 15.93, 0, "F"), "LED 0603 rojo KT-0603R"),
 two("C1", "Device:C", "4.7u", C6, "VBUS", "GND", (260, 150), (4.0, 8.58, 0, "F"), "X5R 10V"),
 two("C2", "Device:C", "4.7u", C6, "VSYS", "GND", (275, 150), (13.9, 13.95, 180, "F"), "X5R 10V"),
 two("C3", "Device:C", "10u", C6, "+3V3", "GND", (290, 150), (13.9, 15.5, 0, "F"), "X5R 10V"),
 two("C4", "Device:C", "4.7u", C6, "VBAT", "GND", (305, 150), (3.9, 13.45, 0, "F"), "X5R 10V"),
 two("C5", "Device:C", "10u", C6, "+3V3", "GND", (320, 150), (14.0, 20.0, 180, "F"), "X5R 10V"),
 two("C6", "Device:C", "100n", C4, "+3V3", "GND", (260, 190), (11.5, 20.3, 180, "F")),
 two("C7", "Device:C", "100n", C4, "+3V3", "GND", (275, 190), (8.0, 17.15, 0, "F")),
 two("C8", "Device:C", "100n", C4, "NRF_RST", "GND", (290, 190), (6.25, 19.9, 180, "F")),
 two("C9", "Device:C", "100n", C4, "BAT_SENSE", "GND", (305, 190), (9.6, 19.35, 0, "F")),
]
for i, (ref, net, x, y) in enumerate([("TP1", "NRF_SWDIO", 4.8, 21.6), ("TP2", "NRF_SWCLK", 6.9, 21.6),
        ("TP3", "STM_SWDIO", 8.6, 20.2), ("TP4", "STM_BOOT0", 10.7, 20.2), ("TP5", "STM_NRST", 12.8, 20.2)]):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val=net, fp=TP, mpn="(pad)", sch=(170 + 15 * i, 235),
                      pcb=(x, y, 0, "B"), nets={"1": net}))
for ref, net, x, sx in (("J3", "VBAT", 16.62, 255), ("J4", "GND", 1.38, 270)):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val="BAT+" if net == "VBAT" else "BAT-",
                      fp=LIB + ":BatHole", mpn="(agujero)", sch=(sx, 235), pcb=(x, 1.25, 0, "F"), nets={"1": net}))
# Referencias LCSC para el montaje
LCSC = {"U2": "C44521811", "U3": "C2861750", "U4": "C32574", "U5": "C15999", "U8": "C3235556",
        "J1": "C165948", "LED1": "C2290", "LED2": "C2286", "R1": "C25905", "R2": "C25905", "R10": "C25890", "R3": "C25741", "R4": "C25755",
        "R5": "C25744", "R6": "C25744", "R7": "C11702", "R8": "C26083", "R9": "C26083", "C1": "C19666", "C2": "C19666", "C4": "C19666",
        "C3": "C19702", "C5": "C19702", "C6": "C1525", "C7": "C1525", "C8": "C1525", "C9": "C1525"}
EASY = os.environ.get("EASY") == "1"   # variante para importar en EasyEDA: sin PWR_FLAG ni redes "unconnected-"
