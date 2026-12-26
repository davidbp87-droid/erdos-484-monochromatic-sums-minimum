#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 code/run_exact.py 90
nice -n 10 python3 code/adversarial.py
echo "PASS publish-484"
