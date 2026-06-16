#!/usr/bin/env python3
import struct

BASE = 0x10000
EHDR = 64
PHDR = 56
OFF  = EHDR + PHDR
VA   = BASE + OFF

MSG_OFF = 8
MSG_VA  = BASE + MSG_OFF

code_va = VA
auipc_pc = code_va + 8
delta = MSG_VA - auipc_pc

print("[+] delta =", delta)

code = bytes.fromhex(
    "93080004"  # li a7,64
    "13051000"  # li a0,1
    "97050000"  # auipc a1,0
    "938585f8"  # addi a1,a1,-120 ; msg in ELF padding
    "13063000"  # li a2,3
    "73000000"  # ecall
    "9308d005"  # li a7,93
    "13050000"  # li a0,0
    "73000000"  # ecall
)

filesz = OFF + len(code)

e_ident = (
    b"\x7fELF" +
    b"\x02\x01\x01\x00" +
    b"FN\n\x00\x00\x00\x00\x00"
)

ehdr = e_ident + struct.pack("<HHIQQQIHHHHHH",
    2,        # ET_EXEC
    0xf3,     # EM_RISCV
    1,
    VA,       # entry
    EHDR,     # phoff
    0,
    0,
    EHDR,
    PHDR,
    1,
    0, 0, 0
)

phdr = struct.pack("<IIQQQQQQ",
    1,        # PT_LOAD
    5,        # RX
    0,
    BASE,
    BASE,
    filesz,
    filesz,
    1         # p_align golf
)

open("rv_golf1", "wb").write(ehdr + phdr + code)
