#!/usr/bin/env python3
"""Fast Deploy Utility for Sinyalci Forex.

1. Builds React/Vite assets (web/ -> web/dist)
2. Reloads local Sinyalci Forex backend process (port 8002)
"""

import os
import signal
import subprocess
import sys
import time

PROJECT_DIR = "/opt/data/Sinyalci_Forex"
WEB_DIR = os.path.join(PROJECT_DIR, "web")


def run_cmd(cmd, cwd=None):
    res = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error executing {cmd}:\n{res.stderr}", file=sys.stderr)
        sys.exit(res.returncode)
    return res.stdout.strip()


def reload_backend():
    # Find running start_dashboard.py process
    ps_cmd = ["pgrep", "-f", "Sinyalci_Forex/start_dashboard.py"]
    res = subprocess.run(ps_cmd, capture_output=True, text=True)
    pids = [int(p) for p in res.stdout.strip().split() if p.isdigit() and int(p) != os.getpid()]

    if pids:
        for pid in pids:
            try:
                os.kill(pid, signal.SIGTERM)
                print(f"   ✓ Eski süreç (PID {pid}) durduruldu.")
            except Exception as e:
                print(f"   ⚠️ PID {pid} durdurulamadı: {e}")
        time.sleep(1)

    # Launch new process
    run_script = os.path.join(PROJECT_DIR, "run.sh")
    log_file = open(os.path.join(PROJECT_DIR, "dashboard.log"), "a")
    proc = subprocess.Popen([run_script], stdout=log_file, stderr=subprocess.STDOUT, start_new_session=True)
    print(f"   ✓ Yeni süreç başlatıldı (PID {proc.pid}).")


def main():
    start_time = time.time()
    print("🚀 Sinyalci Forex Fast Deploy Başlatılıyor...")

    # 1. Build Frontend
    print("📦 [1/2] Web arayüzü derleniyor (npm run build)...")
    run_cmd("npm run build", cwd=WEB_DIR)
    print("   ✓ Web arayüzü derlendi.")

    # 2. Reload backend
    print("🔄 [2/2] Backend servisi yeniden başlatılıyor...")
    reload_backend()

    elapsed = round(time.time() - start_time, 2)
    print(f"✨ Başarılı! Değişiklikler {elapsed} saniyede canlıya alındı.")
    print("🌐 URL: https://forex.atolyehanem.com")


if __name__ == "__main__":
    main()
