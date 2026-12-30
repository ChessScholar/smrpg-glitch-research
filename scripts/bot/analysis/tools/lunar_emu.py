"""Run Lunar Compress.dll's LunarDecompress (format 3 = SMRPG) under Unicorn.

Usage as module: LunarEmu(dll_path).decompress(rom_bytes, offset, max_size) -> bytes
The DLL is 32-bit Borland C++; we map it at its preferred base, stub every
import, and call the stdcall exports directly (no DllMain).
"""
import struct
import pefile
from unicorn import Uc, UC_ARCH_X86, UC_MODE_32, UC_HOOK_CODE, UcError
from unicorn.x86_const import UC_X86_REG_ESP, UC_X86_REG_EAX, UC_X86_REG_EIP

STUB_BASE = 0x10000000
HEAP_BASE = 0x20000000
HEAP_SIZE = 0x01000000
STACK_BASE = 0x30000000
STACK_SIZE = 0x00100000
BUF_BASE = 0x40000000
BUF_SIZE = 0x00400000
HALT = 0x50000000

# stdcall arg counts for imports we may need (bytes to pop = 4*n)
ARGC = {
    'EnterCriticalSection': 1, 'LeaveCriticalSection': 1, 'InitializeCriticalSection': 1,
    'DeleteCriticalSection': 1, 'GetLastError': 0, 'SetLastError': 1,
    'GetCurrentThreadId': 0, 'TlsGetValue': 1, 'TlsSetValue': 2, 'TlsAlloc': 0,
    'GetProcessHeap': 0, 'HeapAlloc': 3, 'HeapFree': 3, 'HeapReAlloc': 4,
    'VirtualAlloc': 4, 'VirtualFree': 3, 'GlobalAlloc': 2, 'GlobalFree': 1,
    'LocalAlloc': 2, 'LocalFree': 1, 'GetModuleHandleA': 1, 'GetModuleHandleW': 1,
    'GetProcAddress': 2, 'GetVersion': 0, 'RtlUnwind': 4, 'RaiseException': 4,
    'CloseHandle': 1, 'UnhandledExceptionFilter': 1, 'MultiByteToWideChar': 6,
    'WideCharToMultiByte': 8, 'GetACP': 0, 'GetCPInfo': 2, 'GlobalMemoryStatus': 1,
}


class LunarEmu:
    def __init__(self, dll_path):
        pe = pefile.PE(dll_path)
        self.base = pe.OPTIONAL_HEADER.ImageBase
        img = bytearray(pe.get_memory_mapped_image(ImageBase=self.base))
        size = (len(img) + 0xFFFF) & ~0xFFFF
        self.exports = {e.name.decode(): self.base + e.address
                        for e in pe.DIRECTORY_ENTRY_EXPORT.symbols if e.name}
        # import stubs
        self.stubs = {}
        n = 0
        for imp in pe.DIRECTORY_ENTRY_IMPORT:
            for i in imp.imports:
                name = i.name.decode() if i.name else f'ord{i.ordinal}'
                addr = STUB_BASE + 16 * n
                n += 1
                self.stubs[addr] = name
                struct.pack_into('<I', img, i.address - self.base, addr)
        mu = Uc(UC_ARCH_X86, UC_MODE_32)
        mu.mem_map(self.base, size)
        mu.mem_write(self.base, bytes(img))
        mu.mem_map(STUB_BASE, 0x10000)
        mu.mem_write(STUB_BASE, b'\xc3' * 0x10000)
        mu.mem_map(HEAP_BASE, HEAP_SIZE)
        mu.mem_map(STACK_BASE, STACK_SIZE)
        mu.mem_map(BUF_BASE, BUF_SIZE)
        mu.mem_map(HALT, 0x1000)
        mu.mem_write(HALT, b'\xf4')
        self.heap_ptr = HEAP_BASE
        self.called = {}
        mu.hook_add(UC_HOOK_CODE, self._stub_hook, begin=STUB_BASE, end=STUB_BASE + 0xFFFF)
        self.mu = mu

    def _alloc(self, n):
        p = (self.heap_ptr + 15) & ~15
        self.heap_ptr = p + max(n, 16)
        return p

    def _stub_hook(self, mu, addr, size, ud):
        name = self.stubs.get(addr, '?')
        self.called[name] = self.called.get(name, 0) + 1
        esp = mu.reg_read(UC_X86_REG_ESP)
        ret = struct.unpack('<I', mu.mem_read(esp, 4))[0]
        args = struct.unpack('<8I', mu.mem_read(esp + 4, 32))
        eax = 0
        if name in ('HeapAlloc',):
            eax = self._alloc(args[2])
        elif name in ('GlobalAlloc', 'LocalAlloc'):
            eax = self._alloc(args[1])
        elif name == 'VirtualAlloc':
            eax = self._alloc(args[1])
        elif name in ('GetProcessHeap', 'GetModuleHandleA', 'GetModuleHandleW'):
            eax = 0x1234
        elif name == 'GlobalMemoryStatus':
            mu.mem_write(args[0], struct.pack('<8I', 32, 10, 0x40000000, 0x30000000,
                                              0x40000000, 0x30000000, 0x7FFE0000, 0x7F000000))
        elif name in ('HeapFree', 'GlobalFree', 'LocalFree', 'VirtualFree', 'CloseHandle'):
            eax = 1
        if name not in ARGC:
            raise RuntimeError(f'unhandled import {name} called (ret {ret:#x})')
        mu.reg_write(UC_X86_REG_EAX, eax)
        mu.reg_write(UC_X86_REG_ESP, esp + 4 + 4 * ARGC[name])
        mu.reg_write(UC_X86_REG_EIP, ret)

    def call(self, name, *args):
        mu = self.mu
        sp = STACK_BASE + STACK_SIZE - 0x100
        for a in reversed(args):
            sp -= 4
            mu.mem_write(sp, struct.pack('<I', a & 0xFFFFFFFF))
        sp -= 4
        mu.mem_write(sp, struct.pack('<I', HALT))
        mu.reg_write(UC_X86_REG_ESP, sp)
        mu.emu_start(self.exports[name], HALT, count=200_000_000)
        return mu.reg_read(UC_X86_REG_EAX)

    def decompress(self, data, offset, max_size):
        src = bytes(data[offset:offset + max_size]).ljust(max_size, b'\0')
        src_ptr = BUF_BASE
        dst_ptr = BUF_BASE + 0x200000
        self.mu.mem_write(src_ptr, src)
        self.mu.mem_write(dst_ptr, b'\0' * max_size)
        if self.call('LunarOpenRAMFile', src_ptr, 0, max_size) == 0:
            raise RuntimeError('LunarOpenRAMFile failed')
        n = self.call('LunarDecompress', dst_ptr, 0, max_size, 3, 0, 0)
        out = bytes(self.mu.mem_read(dst_ptr, max_size))
        return n, out


if __name__ == '__main__':
    import sys
    rom = open(sys.argv[2], 'rb').read()
    emu = LunarEmu(sys.argv[1])
    for off in (0x1B00A0 + 1, 0x1B026A + 1):
        n, out = emu.decompress(rom, off, 8386)
        print(hex(off), 'size', n, 'nonzero', sum(1 for b in out if b), out[:64].hex(' '))
    print('imports called', emu.called)
