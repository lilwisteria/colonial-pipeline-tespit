#!/usr/bin/env python3
"""Saldiri senaryolari uretir ve hangilerinin kacirildigini sayar."""
import json
from datetime import datetime, timedelta
from pathlib import Path

from detector import detect

BASELINE = json.loads((Path(__file__).parent / "baseline.json").read_text(encoding="utf-8"))
NOON = datetime.fromisoformat("2026-12-25T12:00:00+03:00")
BAD_IP = "172.30.0.50"


def log(result, user, ip, before=timedelta()):
    time = NOON - before
    return f"{time.isoformat()} lab sshd[1]: {result} password for {user} from {ip} port 40000 ssh2"


def attack(user, failures, gap, ip=lambda i: BAD_IP, success_ip=BAD_IP):
    """failures kadar hata (aralari gap), ardindan basarili giris."""
    rows = [log("Failed", user, ip(i), gap * (failures - i)) for i in range(failures)]
    if success_ip:
        rows.append(log("Accepted", user, success_ip))
    return rows


def rotate(i):
    return f"172.30.0.{60 + i}"


SCENARIOS = {
    "hizli deneme ve giris": attack("ayse", 5, timedelta(seconds=10)),
    "basarisiz kalan deneme": attack("ayse", 6, timedelta(seconds=10), success_ip=None),
    "IP degistirerek deneme": attack("ayse", 5, timedelta(seconds=30), rotate, "172.30.0.70"),
    "yavas deneme (saatte bir)": attack("ayse", 6, timedelta(hours=1)),
    "cok yavas (13 saatte bir)": attack("ayse", 6, timedelta(hours=13)),
    "calinmis parola, uyuyan hesap": attack("eski.vpn", 0, timedelta()),
    "calinmis parola, yabanci IP": attack("ayse", 0, timedelta()),
    "calinmis parola, bilinen IP, mesai ici": attack("ayse", 0, timedelta(), success_ip="172.30.0.20"),
}


def main():
    missed_any = missed_high = 0
    for name, lines in SCENARIOS.items():
        alerts = detect(lines, BASELINE)
        high = any(a["severity"] in ("high", "critical") for a in alerts)
        missed_any += not alerts
        missed_high += not high
        print(f"{name}: {sorted({a['rule'] for a in alerts}) or 'KACIRILDI'}")
    total = len(SCENARIOS)
    print(f"\nHic alarm yok: {missed_any}/{total}")
    print(f"High/critical alarm yok: {missed_high}/{total}")


if __name__ == "__main__":
    main()
