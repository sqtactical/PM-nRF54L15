/* STM32C071G8U6: 64 KB de flash, 24 KB de RAM */
ENTRY(Reset_Handler)
MEMORY {
  FLASH (rx)   : ORIGIN = 0x08000000, LENGTH = 64K
  RAM (rwx)    : ORIGIN = 0x20000000, LENGTH = 24K - 16
  NOINIT (rw)  : ORIGIN = 0x20005FF0, LENGTH = 16
}
_estack = ORIGIN(RAM) + LENGTH(RAM);
_min_stack = 0x800;

SECTIONS {
  .isr_vector : { KEEP(*(.isr_vector)) } > FLASH
  .text : { *(.text*) *(.rodata*) . = ALIGN(4); } > FLASH
  .ARM.exidx : { *(.ARM.exidx*) } > FLASH
  _sidata = LOADADDR(.data);
  .data : { . = ALIGN(4); _sdata = .; *(.data*) . = ALIGN(4); _edata = .; } > RAM AT > FLASH
  .bss (NOLOAD) : { . = ALIGN(4); _sbss = .; *(.bss*) *(COMMON) . = ALIGN(4); _ebss = .; } > RAM
  .stack (NOLOAD) : { . = ALIGN(8); . += _min_stack; } > RAM
  .noinit (NOLOAD) : { *(.noinit*) } > NOINIT
  /DISCARD/ : { *(.ARM.attributes.unused) }
}
