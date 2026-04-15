#!/usr/bin/env bash
set -e

export PATH="/opt/cmake/bin:$PATH"
cd /home/birchstonereporting/Facilities-Maintenance-Engine
source /home/birchstonereporting/Facilities-Maintenance-Engine/venv/bin/activate
exec python3 /home/birchstonereporting/Facilities-Maintenance-Engine/scripts/oversee_process.py
