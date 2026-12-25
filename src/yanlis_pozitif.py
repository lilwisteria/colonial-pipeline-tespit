#!/usr/bin/env python3
"""Saldiri icermeyen sentetik trafik uretir ve yanlis pozitifleri sayar."""
import random
from collections import Counter
from datetime import datetime, timedelta, timezone

from detector import detect

TZ = timezone(timedelta(hours=3))
USERS = {f"calisan{i}": f"172.30.0.2{i}" for i in range(1, 6)}  # kullanici: ofis IP'si
HOME_IP = "172.30.0.90"


def line(time, result, user, ip):
    return f"{time.isoformat()} lab sshd[1]: {result} password for {user} from {ip} port 40000 ssh2"


def session(time, user, ip, typos):
    """typos kadar yanlis parola, ardindan basarili giris."""
    rows = [(time + timedelta(seconds=10 * i), "Failed", user, ip) for i in range(typos)]
    rows.append((time + timedelta(seconds=10 * typos), "Accepted", user, ip))
    return rows


def build():
    rnd = random.Random(42)  # ayni sonuc her calistirmada tekrar uretilir
    rows = []
    start = datetime(2026, 11, 2, tzinfo=TZ)  # pazartesi
    for day in range(28):
        date = start + timedelta(days=day)
        if date.weekday() >= 5:
            continue
        for user, ip in USERS.items():
            time = date.replace(hour=rnd.randint(8, 17), minute=rnd.randint(0, 59))
            typos = rnd.choices([0, 1, 2], weights=[88, 10, 2])[0]
            rows += session(time, user, ip, typos)
    # Zor ama mesru durumlar (varsayim olarak elle eklendi)
    rows += session(start.replace(day=10, hour=22), "calisan1", USERS["calisan1"], 0)  # fazla mesai
    rows += session(start.replace(day=12, hour=14), "calisan2", HOME_IP, 0)            # evden
    rows += session(start.replace(day=18, hour=10), "calisan3", HOME_IP, 3)            # evden, parola unutmus
    rows.sort()
    baseline = {u: {"last_login": "2026-11-01T09:00:00+03:00", "known_ips": [ip]} for u, ip in USERS.items()}
    return [line(*r) for r in rows], baseline


def main():
    lines, baseline = build()
    alerts = detect(lines, baseline)
    logins = sum(" Accepted " in x for x in lines)
    flagged = len({a["evidence"] for a in alerts})
    print(f"Basarili mesru giris: {logins}")
    print(f"Alarm alan giris: {flagged} (%{100 * flagged / logins:.1f})")
    for rule, count in sorted(Counter(a["rule"] for a in alerts).items()):
        print(f"  {rule}: {count}")


if __name__ == "__main__":
    main()
