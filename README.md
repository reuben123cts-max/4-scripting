# Task 4 – Scripting

## Overview

This repository contains two programs that accept a name as a command-line argument and display a greeting with the current date and time in India Standard Time (IST).

## 1. Bash Script

**Filename:** `hello.sh`

### How to run

Bash is an interpreted scripting language. The Bash interpreter executes the commands in the script.

Make the script executable:

```bash
chmod +x hello.sh
```

Execute the script:

```bash
./hello.sh <name>
```

Alternatively:

```bash
bash hello.sh <name>
```

## 2. Python Script

**Filename:** `hello.py`

### How to run

Python is generally an interpreted programming language. Python source code is compiled into bytecode internally and executed by the Python Virtual Machine.

Execute the script using:

```bash
python3 hello.py <name>
```

## Timezone

Both programs use the `Asia/Kolkata` timezone (Indian Standard Time – IST, UTC+05:30).

## Example Output

```text
Hello <name>, right now the time is 2026-12-18 11:25:00 IST
```

*Note: The displayed date and time will reflect the actual execution time.*

## Files

- `hello.sh` – Bash implementation
- `hello.py` – Python implementation
- `README.md` – Documentation and execution instructions
