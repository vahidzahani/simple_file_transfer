# File Transfer Program

A simple Python program to transfer files between two computers over the network using TCP sockets.  
It supports sending large files, shows progress percentage, and prevents accidental overwriting of existing files on the server.

---

## Author

**vahidzahani.ir**

---

## Features

- Works as **Server** (to receive files) or **Client** (to send files).
- Supports **large files** (>100MB).
- Shows **real-time progress** during file transfer.
- Prevents accidental overwrite on the server; asks for confirmation.
- Saves received files in a dedicated folder `file_transfer`.
- Opens the folder automatically after receiving a file.
- Can handle **multiple consecutive transfers** without restarting.

---

## Requirements

- Python 3.7+
- Works on Windows, Linux, macOS (folder auto-open works on Windows only).
- No external dependencies.

---

## Usage

### Run the program

```bash
python file_transfer.py
