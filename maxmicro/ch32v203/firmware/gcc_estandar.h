/* El GCC de WCH acepta interrupt("WCH-Interrupt-fast"). Los demas lo ignoran sin avisar y el
   manejador volveria con "ret" en vez de "mret". Aqui se quita el atributo y se renombran los tres
   manejadores de main.c; la entrada y la salida estan en ensamblador en interrupciones.S.
   SPDX-License-Identifier: MIT */
#define interrupt(x) used
#define SysTick_Handler            SysTick_Handler_c
#define USB_LP_CAN1_RX0_IRQHandler USB_LP_CAN1_RX0_IRQHandler_c
#define USBWakeUp_IRQHandler       USBWakeUp_IRQHandler_c
