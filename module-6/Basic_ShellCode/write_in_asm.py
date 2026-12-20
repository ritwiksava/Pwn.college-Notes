from pwn import *

context.arch = 'amd64'

shellcode = asm("""
    mov eax, 1
    mov edi, 1
    lea rsi, [rip + message]
    mov edx, message_end - message
    syscall

    mov eax, 60
    xor edi, edi
    syscall

message:
    .ascii "Hello from shellcode!\\n"
message_end:
""")

print("Shellcode disassembly:")
print(disasm(shellcode))

print("Shellcode bytes:")
print(hexdump(shellcode))

with open("shellcode.bin", "wb") as f:
    f.write(shellcode)
