# FileSleuth

**A Python-based static file inspection and analysis tool.**

FileSleuth is a cybersecurity project designed to inspect files, identify their actual formats, analyze binary data and detect potentially suspicious file characteristics without executing them.

## Features

- **File Identification:** Identifies file formats using binary signatures (magic bytes).
- **Hash Calculation:** Generates SHA-256 file hashes.
- **Extension Analysis:** Compares file extensions against detected file types.
- **Double Extension Detection:** Identifies potentially misleading file extensions.
- **Binary Analysis:** Inspects and interprets raw binary data.
- **String Extraction:** Extracts readable strings from files.
- **File Inspection:** Examines file properties and contents.

## Technologies

- Python 3
- hashlib
- struct
- pathlib
- re
- json

## Installation

Clone the repository:

```bash
git clone https://github.com/RayanNajam/FileSleuth.git
```

Navigate into the project directory:

```bash
cd Filesleuth
```

Install dependencies(NOT YET NEEDED):

```bash
pip install -r requirements.txt
```

## Usage

Run FileSleuth(further development ongoing):

```bash
python -m filesleuth.FileSleuth
```

Follow the program prompts to analyze a file.

## Project Structure

```text
Filesleuth/
│
├── filesleuth/
│   ├── FileSleuth.py
│   ├── hash_calculator.py
│   ├── binary.py
│   └── string_handle.py
│
├── reports/
|   └── report.json
│
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Disclaimer

FileSleuth is a beginner educational cybersecurity project.

Its not meant to be used at a professional level just for learning purposes as it doesnt give analysis in detail

It performs static file inspection and does not intentionally execute analyzed files.

Its findings are indicators for further investigation, not definitive malware classifications.

Always handle unknown files cautiously.

## Development Status

Currently under development.

## Author

Rayan Najam
A junior cyber developer
