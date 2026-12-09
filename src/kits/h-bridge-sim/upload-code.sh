#!/usr/bin/env bash
# Upload the h-bridge-sim MicroPython programs to an attached Raspberry Pi Pico.
#
# Usage:
#   ./upload-code.sh                 # upload every .py file in this folder
#   ./upload-code.sh main.py 20-motor-test.py   # upload just these files
#
# The Pico's serial port is found automatically. To pick one yourself:
#   PICO_PORT=/dev/cu.usbmodem1101 ./upload-code.sh
#
# Requires mpremote (pip install mpremote).

set -euo pipefail

# Work from this script's folder so it can be run from anywhere.
cd "$(dirname "$0")"

if ! command -v mpremote >/dev/null 2>&1; then
    echo "Error: mpremote is not installed. Install it with: pip install mpremote" >&2
    exit 1
fi

# Find the Pico's serial port.
PORT="${PICO_PORT:-}"
if [ -z "$PORT" ]; then
    for p in /dev/cu.usbmodem* /dev/ttyACM*; do
        if [ -e "$p" ]; then
            PORT="$p"
            break
        fi
    done
fi
if [ -z "$PORT" ]; then
    echo "Error: no Pico found. Plug it in, or set PICO_PORT." >&2
    exit 1
fi

# Choose the files to upload.
if [ "$#" -gt 0 ]; then
    FILES=("$@")
else
    FILES=(*.py)
fi

echo "Uploading ${#FILES[@]} file(s) to the Pico on $PORT"

# Stop any running program (and its motors) before copying.
# This also checks that no other program (such as Thonny) is holding the port.
if ! mpremote connect "$PORT" soft-reset >/dev/null 2>&1; then
    echo "Error: can't open $PORT. If Thonny is open, close it (or click" >&2
    echo "Run > Disconnect in Thonny), then run this script again." >&2
    exit 1
fi

for f in "${FILES[@]}"; do
    if [ ! -f "$f" ]; then
        echo "Error: $f not found" >&2
        exit 1
    fi
    echo "  $f"
    mpremote connect "$PORT" cp "$f" ":$f" >/dev/null
done

echo "Done. Files on the Pico:"
mpremote connect "$PORT" fs ls :
