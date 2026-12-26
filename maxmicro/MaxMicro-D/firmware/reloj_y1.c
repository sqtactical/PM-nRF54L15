/*
 * MaxMicro D (CH32V203G6U6): arranque con el oscilador Y1 de 8 MHz.
 * MaxMicro D: start-up from the 8 MHz oscillator Y1.
 *
 * Sustituye a SystemInit() de DAPLink. Si Y1 no responde, usa el reloj interno, como el original.
 * Replaces DAPLink's SystemInit(). If Y1 does not respond, it falls back to the internal clock.
 *
 * SPDX-License-Identifier: MIT
 */
#include "ch32v20x.h"

/* SystemInit() original, renombrada al compilar (ver compilar.ps1) */
extern void SystemInit_HSI(void);

/* Y1 tarda 3 ms como mucho. A 8 MHz, estas vueltas son bastante mas de 10 ms. */
#define ESPERA_Y1 16000

void SystemInit(void)
{
    /* GCC estandar: los manejadores guardan los registros por software, asi que se desactivan
       el apilado por hardware y el anidamiento que activa el arranque de WCH (INTSYSCR). */
    __asm volatile("csrw 0x804, zero");

    /* Relojes a su estado de reset, funcionando con el HSI */
    RCC->CTLR |= RCC_HSION;
    while((RCC->CTLR & RCC_HSIRDY) == 0) { }
    RCC->CFGR0 &= ~RCC_SW;
    while((RCC->CFGR0 & RCC_SWS) != 0) { }
    RCC->CTLR &= ~(RCC_HSEON | RCC_CSSON | RCC_PLLON);
    RCC->CTLR &= ~RCC_HSEBYP;
    RCC->CFGR0 = 0;
    RCC->INTR = 0x009F0000;

    /* Y1 es un oscilador, no un cristal: HSEBYP antes que HSEON */
    RCC->CTLR |= RCC_HSEBYP;
    RCC->CTLR |= RCC_HSEON;
    for(volatile uint32_t i = 0; i < ESPERA_Y1 && (RCC->CTLR & RCC_HSERDY) == 0; i++) { }

    if((RCC->CTLR & RCC_HSERDY) == 0)
    {
        RCC->CTLR &= ~RCC_HSEON;
        RCC->CTLR &= ~RCC_HSEBYP;
        SystemInit_HSI();
        return;
    }

    /* 8 MHz x 18 = 144 MHz; APB1 = 72 MHz; USB = 144 / 3 = 48 MHz (lo pone main.c) */
    RCC->CFGR0 = RCC_HPRE_DIV1 | RCC_PPRE2_DIV1 | RCC_PPRE1_DIV2
               | RCC_PLLSRC_HSE | RCC_PLLXTPRE_HSE | RCC_PLLMULL18;
    RCC->CTLR |= RCC_PLLON;
    while((RCC->CTLR & RCC_PLLRDY) == 0) { }
    RCC->CFGR0 = (RCC->CFGR0 & ~RCC_SW) | RCC_SW_PLL;
    while((RCC->CFGR0 & RCC_SWS) != RCC_SWS_PLL) { }
}
