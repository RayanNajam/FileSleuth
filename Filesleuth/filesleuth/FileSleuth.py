from pathlib import Path
lazy import json
lazy import time
lazy import hash_calculator as hc
lazy import binary as bin
lazy import string_handle as st

#please change this path depending on your computer
path = Path("C:/Users/User/coding/Filesleuth/json/report.json")

RESET = "\033[0m"

DARK_GREEN = "\033[32m"
LIGHT_GREEN = "\033[92m"

DARK_YELLOW = "\033[33m"
LIGHT_YELLOW = "\033[93m"
YELLOW = "\033[63m]"

DARK_RED = "\033[31m"
LIGHT_RED = "\033[91m"

DARK_BLUE = "\033[34m"
LIGHT_BLUE = "\033[94m"

BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[32m" 

file_extension = {
    # Documents
    ".txt": "Text File",
    ".pdf": "PDF Document",
    ".doc": "Microsoft Word Document",
    ".docx": "Microsoft Word Document",
    ".odt": "OpenDocument Text",
    ".rtf": "Rich Text Format",
    ".tex": "LaTeX Document",
    ".md": "Markdown File",
    ".csv": "Comma Separated Values",
    ".tsv": "Tab Separated Values",
    ".xls": "Microsoft Excel Spreadsheet",
    ".xlsx": "Microsoft Excel Spreadsheet",
    ".ods": "OpenDocument Spreadsheet",
    ".ppt": "Microsoft PowerPoint Presentation",
    ".pptx": "Microsoft PowerPoint Presentation",
    ".odp": "OpenDocument Presentation",

    # Images
    ".jpg": "JPEG Image",
    ".jpeg": "JPEG Image",
    ".png": "PNG Image",
    ".gif": "GIF Image",
    ".bmp": "Bitmap Image",
    ".webp": "WebP Image",
    ".svg": "Scalable Vector Graphics",
    ".ico": "Icon File",
    ".tif": "TIFF Image",
    ".tiff": "TIFF Image",
    ".heic": "HEIC Image",
    ".heif": "HEIF Image",
    ".raw": "RAW Image",
    ".psd": "Adobe Photoshop Document",
    ".ai": "Adobe Illustrator File",
    ".eps": "Encapsulated PostScript",

    # Audio
    ".mp3": "MP3 Audio",
    ".wav": "WAV Audio",
    ".ogg": "OGG Audio",
    ".flac": "FLAC Audio",
    ".aac": "AAC Audio",
    ".m4a": "MPEG-4 Audio",
    ".wma": "Windows Media Audio",
    ".mid": "MIDI Audio",
    ".midi": "MIDI Audio",
    ".opus": "Opus Audio",

    # Video
    ".mp4": "MP4 Video",
    ".mkv": "Matroska Video",
    ".avi": "AVI Video",
    ".mov": "QuickTime Video",
    ".wmv": "Windows Media Video",
    ".flv": "Flash Video",
    ".webm": "WebM Video",
    ".mpeg": "MPEG Video",
    ".mpg": "MPEG Video",
    ".m4v": "MPEG-4 Video",
    ".3gp": "3GPP Video",

    # Archives and Compression
    ".zip": "ZIP Archive",
    ".rar": "RAR Archive",
    ".7z": "7-Zip Archive",
    ".tar": "TAR Archive",
    ".gz": "GZIP Archive",
    ".bz2": "BZIP2 Archive",
    ".xz": "XZ Archive",
    ".zst": "Zstandard Archive",
    ".tgz": "Compressed TAR Archive",
    ".iso": "Disk Image",
    ".img": "Disk Image",
    ".cab": "Windows Cabinet Archive",

    # Executables and Binary Files
    ".exe": "Windows Executable",
    ".dll": "Dynamic Link Library",
    ".sys": "Windows System Driver",
    ".msi": "Windows Installer Package",
    ".com": "DOS Executable",
    ".scr": "Windows Screensaver Executable",
    ".bat": "Windows Batch File",
    ".cmd": "Windows Command Script",
    ".sh": "Shell Script",
    ".bin": "Binary File",
    ".elf": "Executable and Linkable Format",
    ".so": "Shared Object Library",
    ".o": "Object File",
    ".obj": "Object File",
    ".lib": "Static Library",
    ".a": "Static Library",
    ".dylib": "Dynamic Library",
    ".app": "macOS Application",

    # Programming and Development
    ".py": "Python Source Code",
    ".pyc": "Python Bytecode",
    ".pyw": "Python Windows Script",
    ".c": "C Source Code",
    ".h": "C Header File",
    ".cpp": "C++ Source Code",
    ".hpp": "C++ Header File",
    ".cc": "C++ Source Code",
    ".cs": "C# Source Code",
    ".java": "Java Source Code",
    ".class": "Java Bytecode",
    ".jar": "Java Archive",
    ".js": "JavaScript File",
    ".mjs": "JavaScript Module",
    ".ts": "TypeScript File",
    ".jsx": "React JavaScript File",
    ".tsx": "React TypeScript File",
    ".html": "HTML Document",
    ".htm": "HTML Document",
    ".css": "CSS Stylesheet",
    ".scss": "SCSS Stylesheet",
    ".php": "PHP Script",
    ".rb": "Ruby Script",
    ".go": "Go Source Code",
    ".rs": "Rust Source Code",
    ".swift": "Swift Source Code",
    ".kt": "Kotlin Source Code",
    ".kts": "Kotlin Script",
    ".lua": "Lua Script",
    ".pl": "Perl Script",
    ".r": "R Source Code",
    ".sql": "SQL Database Script",
    ".asm": "Assembly Source Code",
    ".s": "Assembly Source Code",
    ".wasm": "WebAssembly Binary",
    ".ipynb": "Jupyter Notebook",

    # Configuration and Data
    ".json": "JSON Data",
    ".xml": "XML Document",
    ".yaml": "YAML Configuration",
    ".yml": "YAML Configuration",
    ".toml": "TOML Configuration",
    ".ini": "INI Configuration",
    ".cfg": "Configuration File",
    ".conf": "Configuration File",
    ".env": "Environment Variables File",
    ".log": "Log File",
    ".dat": "Data File",
    ".db": "Database File",
    ".sqlite": "SQLite Database",
    ".sqlite3": "SQLite Database",
    ".mdb": "Microsoft Access Database",
    ".accdb": "Microsoft Access Database",
    ".bak": "Backup File",
    ".tmp": "Temporary File",
    ".cache": "Cache File",

    # Web and Network
    ".url": "Internet Shortcut",
    ".webloc": "macOS Web Shortcut",
    ".torrent": "BitTorrent Metadata",
    ".pcap": "Packet Capture File",
    ".pcapng": "Packet Capture File",
    ".har": "HTTP Archive",
    ".pem": "Privacy Enhanced Mail Certificate",
    ".crt": "Digital Certificate",
    ".cer": "Digital Certificate",
    ".der": "DER Certificate",
    ".key": "Cryptographic Key",
    ".p12": "PKCS#12 Certificate",
    ".pfx": "PKCS#12 Certificate",
    ".csr": "Certificate Signing Request",
    ".ovpn": "OpenVPN Configuration",
    ".conf": "Network Configuration File",

    # Windows and System
    ".lnk": "Windows Shortcut",
    ".reg": "Windows Registry File",
    ".mui": "Multilingual User Interface File",
    ".manifest": "Application Manifest",
    ".vhd": "Virtual Hard Disk",
    ".vhdx": "Virtual Hard Disk",
    ".vmdk": "VMware Virtual Disk",
    ".vdi": "VirtualBox Virtual Disk",
    ".ova": "Open Virtual Appliance",
    ".ovf": "Open Virtualization Format",

    # Cybersecurity and Reverse Engineering
    ".yar": "YARA Rule File",
    ".yara": "YARA Rule File",
    ".rules": "Detection Rules File",
    ".sig": "Signature File",
    ".hex": "Hexadecimal Data File",
    ".dump": "Memory Dump File",
    ".dmp": "Crash Dump File",
    ".core": "Core Dump File",
    ".pdb": "Program Database Debug Symbols",
    ".idb": "IDA Database",
    ".i64": "IDA 64-bit Database",
    ".gpr": "Ghidra Project File",
    ".rep": "Ghidra Repository File",
    ".apk": "Android Application Package",
    ".dex": "Dalvik Executable",
    ".aab": "Android App Bundle",
    ".ipa": "iOS Application Archive",
    ".mobileconfig": "Apple Configuration Profile",
    ".plist": "Apple Property List",
    ".keystore": "Java Keystore",
    ".jks": "Java KeyStore",

    # Fonts
    ".ttf": "TrueType Font",
    ".otf": "OpenType Font",
    ".woff": "Web Open Font Format",
    ".woff2": "Web Open Font Format 2",

    # 3D and CAD
    ".stl": "3D Model",
    ".obj": "3D Object Model",
    ".fbx": "Filmbox 3D Model",
    ".blend": "Blender Project",
    ".gltf": "GL Transmission Format",
    ".glb": "Binary GL Transmission Format",
    ".dae": "COLLADA 3D Model",
    ".step": "STEP CAD Model",
    ".stp": "STEP CAD Model",
    ".dwg": "AutoCAD Drawing",
    ".dxf": "Drawing Exchange Format",

    # E-books
    ".epub": "EPUB E-book",
    ".mobi": "Mobipocket E-book",
    ".azw": "Amazon Kindle E-book",
    ".azw3": "Amazon Kindle E-book",
    ".fb2": "FictionBook E-book",

    # Miscellaneous
    ".torrent": "Torrent Metadata",
    ".bak": "Backup File",
    ".old": "Old Backup File",
    ".swp": "Swap File",
    ".swo": "Swap File",
    ".lock": "Lock File",
    ".pid": "Process ID File",
    ".desktop": "Linux Desktop Entry",
    ".service": "Linux Systemd Service File",
    ".plist": "Property List File"
}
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

def detect_double_extension(file):

    extensions = Path(file).suffixes

    if len(extensions) > 1:
        return True

    return False


def extension_checker(file):
    size = len(file)
    extension = file[size-3:]
    if extension[0] != ".":
        extension = "." + extension
    for key, value in file_extension.items():
        if key == extension:
            filetype = value
    return extension
    
def processes(file):
    extension = extension_checker(file)
    hash_file = hc.hash_maker(file, extension)
    if extension in executables:
        hex_format, Pe_sig, Mz_sig, struct_form = bin.binary(file, extension)
        if Pe_sig == True:
            filetype = "Windows PE executable"
        else:
            for key,value in file_extension.items():
                if key == extension:
                    filetype = value
    else:
        hex_format = bin.binary(file,extension)
    for key,value in file_extension.items():
        if key == extension:
            filetype = value
    read_string = st.string_reading(file)
    if detect_double_extension(file):
       double_extension_stat =  fr"{DARK_YELLOW}[!]{RESET}{LIGHT_YELLOW}Double extension detected!{RESET}"
    else:
        double_extension_stat = fr"{GREEN}[+]{RESET} No double extension detected."
    
    print(fr"""{BLUE}
    ========== FILESLEUTH ==========
    File:{RESET}{DARK_BLUE}{file}{RESET}{LIGHT_BLUE}

    File Type: {filetype}
    Extension: {extension}
    {double_extension_stat}

    File Hash:{RESET}{GREEN}{hash_file}{RESET}{BLUE}

    Readable strings:{RESET}{YELLOW}{read_string}{RESET}""")

    if extension in executables:
        print(fr"""{BLUE}PE file signature:{RESET}{YELLOW}{Pe_sig}{RESET}{BLUE}
        Mz file signature:{RESET}{YELLOW}{Mz_sig}{RESET}{BLUE}

        Binary interpretation:{RESET}{YELLOW}{struct_form}{RESET}

        """)
    

    print("Do you want Hex format? [y/n]")
    answer = input(">>").lower().strip()
    if answer == 'y':
        print("HEX FORMAT CREATING[", end="", flush = True)
        for i in range(5):
            time.sleep(0.5)
            print("#", end="", flush = True)
        print("]\n>> DONE")
        for i, hexadecimal in enumerate(hex_format):
            start = i * 8
            end = start + len(hexadecimal)
            print(f"Bytes {start}-{end}: {hexadecimal.hex(' ')}")
    print("Do you want the stuff to be enter into a json file?[y/n]")
    answer = input(">>").lower().strip()
    if answer == "y": 
        report = [
            {

                "File": file,
                "File Type": filetype,
                "Extension": extension, 
                "File Hash": hash_file,
                "Readable strings": read_string,
            }
        ]
        with open(path, 'w') as f:
            json.dump(report,f,indent=4)
        if extension in executables:
            report2nd = [
                {
                    "PE file signature": Pe_sig,
                    "Mz file signature": Mz_sig,
                    "Binary interpretation":struct_form,
                }
            ]
            with open(path, 'a') as f:
                json.dump(report2nd,f,indent=4)

def usr_input():
    print(fr"""{CYAN}  
    ______ _ _      _____ _           _   _
    |  ____(_) |    / ____| |         | | | |
    | |__   _| | ___| (___ | | ___ _   _| |_| |__
    |  __| | | / __|\___ \| |/ _ \ | | | __| '_ \
    | |    | | \__ \____) | |  __/ |_| | |_| | | |
    |_|    |_|_|___/_____/|_|\___|\__,_|\__|_| |_|

       [ FILESLEUTH ]  v1.0
       --------------------------------
       FILE INSPECTION & ANALYSIS TOOL
       --------------------------------{RESET}""")
    print(fr"""{CYAN}> Initializing FileSleuth{RESET}""", end="", flush = True)
    for i in range(3):
        time.sleep(0.5)
        print(".", end="", flush = True)
    print(fr"""{CYAN}> Ready for inspection.{RESET}""")
    file = input("ENTER FILE NAME OR PATH DEPENDING ON WHETHER ITS IN THE SAME DIRECTORY OR NOT INCLUDING EXTENSION:  \n")
    return file

file = usr_input()
processes(file)