// SPDX-License-Identifier: MIT
// PM-nRF54L15 rev C.2: puente USB-serie y programador CMSIS-DAP en el STM32C071.
#include "board.h"
#include "tusb.h"

#define DFU_MAGIC     0x44465521u
#define SYSTEM_MEMORY 0x1FFF0000u   // cargador DFU de fábrica (AN2606)
#define VBUS_OFF_MS   50u           // sin USB durante este tiempo: a dormir

extern uint32_t _sidata, _sdata, _edata, _sbss, _ebss, _estack;
__attribute__((section(".noinit"), used)) static volatile uint32_t dfu_flag;
static volatile uint32_t ms;

int main(void);

//--------------------------------------------------------------------+ arranque
__attribute__((naked, noreturn)) static void jump_to(uint32_t sp, uint32_t pc) {
  __asm volatile("msr msp, %0\n bx %1\n" : : "r"(sp), "r"(pc));
}

__attribute__((noreturn, used)) void Reset_Handler(void) {
  if (dfu_flag == DFU_MAGIC) {      // la RAM se conserva en un reset por software
    dfu_flag = 0;
    RCC->APBENR2 |= RCC_APBENR2_SYSCFGEN;
    (void)RCC->APBENR2;
    SYSCFG->CFGR1 = (SYSCFG->CFGR1 & ~SYSCFG_CFGR1_MEM_MODE) | SYSCFG_CFGR1_MEM_MODE_0;
    __DSB();
    __ISB();
    jump_to(*(volatile uint32_t *)SYSTEM_MEMORY, *(volatile uint32_t *)(SYSTEM_MEMORY + 4u));
  }
  dfu_flag = 0;
  for (uint32_t *d = &_sdata, *s = &_sidata; d < &_edata;) *d++ = *s++;
  for (uint32_t *d = &_sbss; d < &_ebss;) *d++ = 0;
  main();
  NVIC_SystemReset();
}

__attribute__((noreturn)) static void fault(void) { NVIC_SystemReset(); }
static void unused_irq(void) {}
static void systick(void) { ms++; }
static void usb_irq(void) { tud_int_handler(0); }

typedef void (*vector_t)(void);
__attribute__((section(".isr_vector"), used)) static const vector_t vectors[16 + 32] = {
    [0] = (vector_t)&_estack, [1] = Reset_Handler, [2] = unused_irq, [3] = fault,
    [11] = unused_irq, [14] = unused_irq, [15] = systick,
    [16 + USB_DRD_FS_IRQn] = usb_irq,   // la única interrupción de periférico que se activa
};

//--------------------------------------------------------------------+ sistema
uint32_t millis(void) { return ms; }

static void clock_init(void) {
  // SYSCLK = HSI a 48 MHz. El USB usa HSIUSB48, ajustado por CRS con las tramas del PC: sin cristal.
  FLASH->ACR = (FLASH->ACR & ~FLASH_ACR_LATENCY) | FLASH_ACR_LATENCY_0 | FLASH_ACR_PRFTEN | FLASH_ACR_ICEN;
  while ((FLASH->ACR & FLASH_ACR_LATENCY) != FLASH_ACR_LATENCY_0) {}
  RCC->CR &= ~(RCC_CR_HSIDIV | RCC_CR_SYSDIV);
  RCC->CR |= RCC_CR_HSIUSB48ON;
  while (!(RCC->CR & RCC_CR_HSIUSB48RDY)) {}

  RCC->IOPENR |= RCC_IOPENR_GPIOAEN | RCC_IOPENR_GPIOBEN;
  RCC->AHBENR |= RCC_AHBENR_DMA1EN;
  RCC->APBENR1 |= RCC_APBENR1_PWREN | RCC_APBENR1_CRSEN | RCC_APBENR1_USBEN | RCC_APBENR1_TIM2EN;
  RCC->APBENR2 |= RCC_APBENR2_SYSCFGEN | RCC_APBENR2_USART1EN;
  RCC->CCIPR2 &= ~RCC_CCIPR2_USBSEL;
  CRS->CR |= CRS_CR_AUTOTRIMEN | CRS_CR_CEN;   // la fuente por defecto ya es el SOF del USB

  // TIM2 a 1 MHz: marca de tiempo de CMSIS-DAP
  TIM2->PSC = CPU_HZ / 1000000u - 1u;
  TIM2->EGR = TIM_EGR_UG;
  TIM2->CR1 = TIM_CR1_CEN;
  SysTick_Config(CPU_HZ / 1000u);
}

static void pins_init(void) {
  nrf_reset(false);                                  // antes de activar la salida
  GPIOB->OTYPER |= 1u << PIN_NRST;
  pin_mode(GPIOB, PIN_NRST, MODE_OUT);
  pin_mode(GPIOA, PIN_VBUS, MODE_IN);                // divisor externo 100k/150k
}

// Shutdown: decenas de nA. Al volver el USB, WKUP1 provoca un reset completo.
__attribute__((noreturn)) static void sleep_until_usb(void) {
  __disable_irq();
  SysTick->CTRL = 0;
  NVIC->ICER[0] = 0xFFFFFFFFu;
  NVIC->ICPR[0] = 0xFFFFFFFFu;
  SCB->ICSR = SCB_ICSR_PENDSTCLR_Msk;
  USB_DRD_FS->BCDR = 0;

  // RX del nRF en alto con una resistencia interna, para que no quede al aire
  PWR->PUCRB = PWR_PUCRB_PU6;
  PWR->CR4 &= ~PWR_CR4_WP1;                          // flanco de subida
  PWR->CR3 |= PWR_CR3_APC | PWR_CR3_EWUP1;
  PWR->SCR = PWR_SCR_CWUF1 | PWR_SCR_CSBF;
  PWR->CR1 = (PWR->CR1 & ~PWR_CR1_LPMS) | PWR_CR1_LPMS_2;
  SCB->SCR |= SCB_SCR_SLEEPDEEP_Msk;
  __DSB();
  // Si el USB ha vuelto justo ahora, su flanco puede haberse perdido
  if (!vbus_present()) __WFI();
  NVIC_SystemReset();
}

void reboot_to_dfu(void) {
  tud_disconnect();
  for (uint32_t t = ms; ms - t < 50u;) {}
  dfu_flag = DFU_MAGIC;
  NVIC_SystemReset();
}

int main(void) {
  clock_init();
  pins_init();

  // VBUS tiene que mantenerse estable antes de encender el USB
  for (uint32_t t = ms; ms - t < 10u;) {
    if (!vbus_present()) sleep_until_usb();
  }

  uart_init();
  dap_init();
  tusb_rhport_init_t const cfg = {.role = TUSB_ROLE_DEVICE, .speed = TUSB_SPEED_FULL};
  tusb_init(0, &cfg);

  uint32_t vbus_seen = ms;
  while (1) {
    tud_task();
    uart_task();
    dap_task();
    nrf_task();
    if (vbus_present()) vbus_seen = ms;
    else if (ms - vbus_seen >= VBUS_OFF_MS) sleep_until_usb();
  }
}
