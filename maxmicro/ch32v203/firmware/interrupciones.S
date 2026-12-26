/* Entrada y salida de las interrupciones de DAPLink para un GCC sin las extensiones de WCH.
   Guarda los 16 registros que una funcion de C puede cambiar, llama al manejador y vuelve con mret.
   SPDX-License-Identifier: MIT */

.macro manejador nombre
    .section .text.\nombre, "ax", @progbits
    .global \nombre
    .type \nombre, @function
    .align 2
\nombre:
    addi sp, sp, -64
    sw ra, 0(sp)
    sw t0, 4(sp)
    sw t1, 8(sp)
    sw t2, 12(sp)
    sw a0, 16(sp)
    sw a1, 20(sp)
    sw a2, 24(sp)
    sw a3, 28(sp)
    sw a4, 32(sp)
    sw a5, 36(sp)
    sw a6, 40(sp)
    sw a7, 44(sp)
    sw t3, 48(sp)
    sw t4, 52(sp)
    sw t5, 56(sp)
    sw t6, 60(sp)
    call \nombre\()_c
    lw ra, 0(sp)
    lw t0, 4(sp)
    lw t1, 8(sp)
    lw t2, 12(sp)
    lw a0, 16(sp)
    lw a1, 20(sp)
    lw a2, 24(sp)
    lw a3, 28(sp)
    lw a4, 32(sp)
    lw a5, 36(sp)
    lw a6, 40(sp)
    lw a7, 44(sp)
    lw t3, 48(sp)
    lw t4, 52(sp)
    lw t5, 56(sp)
    lw t6, 60(sp)
    addi sp, sp, 64
    mret
    .size \nombre, . - \nombre
.endm

manejador SysTick_Handler
manejador USB_LP_CAN1_RX0_IRQHandler
manejador USBWakeUp_IRQHandler
