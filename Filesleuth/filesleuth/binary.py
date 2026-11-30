lazy import struct

executables = [
    ".exe",
    ".dll",
    ".sys",
    ".msi",
    ".com",
    ".scr",
    ".bat",
    ".cmd",
    ".sh",
    ".bin",
    ".elf",
    ".so",
    ".o",
    ".obj",
    ".lib",
    ".a",
    ".dylib",
    ".app"
]


def binary(file, extension):
    hex_format: list[bytes] = []
    with open(file, 'rb') as f:
        data = f.read()

    if extension in executables:
        if data[:2] == b"MZ":
            Mz_sig = True
            # Read PE header offsewt
            pe_offset = struct.unpack("<I", data[0x3C:0x40])[0]

            # Check PE signature
            if data[pe_offset:pe_offset+4] == b"PE\0\0":
                Pe_sig = True
            else:
                Pe_sig = False
        else:
            Mz_sig = False
    else:
        pass

    with open(file, "rb") as file:

        while True:
            filehex = file.read(8)

            if not filehex:
                break
            hex_format.append(filehex)
    struct_form = struct.unpack("<IHH", data[:8])
    if extension in executables:
        return hex_format, Pe_sig, Mz_sig, struct_form
    else:
        return hex_format
