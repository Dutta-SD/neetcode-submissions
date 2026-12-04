import struct


def hex_dump(data: bytes, width: int = 16) -> None:
    """Print raw bytes in Wireshark-style hex + ASCII format."""
    for offset in range(0, len(data), width):
        chunk = data[offset : offset + width]
        hex_part = " ".join(f"{b:02x}" for b in chunk)
        ascii_part = "".join(chr(b) if 32 <= b <= 126 else "." for b in chunk)
        print(f"{offset:04x}  {hex_part:<{width * 3}}  {ascii_part}")


# 1. Single integer: Big-Endian vs. Little-Endian
num = 0x45F2  # 17906 in decimal
big_bytes = num.to_bytes(2, "big")
little_bytes = num.to_bytes(2, "little")

print("=== 1. Endianness Check (0x45F2) ===")
print(f"Big-endian (network):   {big_bytes.hex(' ')}")
print(f"Little-endian (macOS):  {little_bytes.hex(' ')}")
print(f"Read back correctly:    0x{int.from_bytes(big_bytes, 'big'):04x}")
print(f"Read with wrong order:  0x{int.from_bytes(little_bytes, 'big'):04x}\n")


# 2. Pack a mock 8-byte binary header in network byte order
# '!' = big-endian (network), B = 1 byte, H = 2 bytes, I = 4 bytes
version = 1
flags = 0
dest_port = 80  # 0x0050
seq_num = 1000  # 0x000003e8

header = struct.pack("!BBHI", version, flags, dest_port, seq_num)
payload = b"Hello!"
packet = header + payload

print("=== 2. Packed Packet Hex Dump ===")
hex_dump(packet)

# 3. Unpack the header back into Python integers
u_ver, u_flags, u_port, u_seq = struct.unpack("!BBHI", packet[:8])
print("\n=== 3. Unpacked Header ===")
print(f"Version={u_ver}, Flags={u_flags}, Port={u_port}, Seq={u_seq}")
