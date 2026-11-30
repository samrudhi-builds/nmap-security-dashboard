#!/usr/bin/env bash
set -o errexit

# The hosted app does not run Nmap.
python -m pip install -r requirements.txt
