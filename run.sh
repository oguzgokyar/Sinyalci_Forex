#!/usr/bin/env bash
cd /opt/data/Sinyalci_Forex
export HOST=0.0.0.0
export PORT=8002
exec /opt/data/Sinyalci_Forex/.venv/bin/python /opt/data/Sinyalci_Forex/start_dashboard.py
