import hashlib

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

def hash_maker(file, extension):
    
    if extension in executables:
        with open(file,"rb") as f:
            file_encoded = f.read()
    else:
        with open(file, "r") as f:
            filename = f.read()
            file_encoded = filename.encode('utf-8')
    
    file_hash = hashlib.sha256(file_encoded).hexdigest()
    return file_hash
