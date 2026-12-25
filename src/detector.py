#!/usr/bin/env python3
"""Colonial Pipeline senaryosu: SSH auth.log uzerinde tespit araci (v3)."""
import argparse
import json
import re
from datetime import datetime, timedelta
from pathlib import Path

# Ornek: 2026-12-24T17:34:36.122110+03:00 host sshd[12]: Accepted password for ali from 1.2.3.4 port 5 ssh2
LINE = re.compile(
    r"^(?P<time>\S+) \S+ sshd(?:-session)?\[\d+\]: (?P<result>Accepted|Failed) \S+ "
    r"for (?:invalid user )?(?P<user>.*) from (?P<ip>\S+) port \d+ ssh2(?::.*)?$"
)

BAD_USERS = {"admin", "test", "oracle", "root", "guest", "vpn"}  # imza listesi
SHORT = (timedelta(minutes=10), 5)    # hizli deneme: 10 dakikada 5 hata
LONG = (timedelta(hours=24), 10)      # yavas deneme: 24 saatte 10 hata
FEW_FAILURES = 3                      # bilinmeyen IP ile birlikte supheli
DORMANT = timedelta(days=90)          # bu kadar giris yoksa hesap "uykuda"
WORK_HOURS = range(8, 19)             # 08:00 - 18:59


def alert(event, rule, technique, severity):
    return {
        "timestamp": event["time"].isoformat(),
        "source": event["ip"],
        "user": event["user"],
        "rule": rule,
        "attack_id": technique,
        "severity": severity,
        "evidence": event["line"],
    }


def parse(line):
    match = LINE.match(line.rstrip("\r\n"))
    if not match:
        return None
    event = match.groupdict()
    event["time"] = datetime.fromisoformat(event["time"])
    event["line"] = line.strip()
    return event


def detect(lines, baseline):
    """baseline: {kullanici: {"last_login": ISO tarih, "known_ips": [...]}}"""
    failures = []  # son 24 saatteki hatali denemeler
    last_login = {u: datetime.fromisoformat(d["last_login"]) for u, d in baseline.items()}
    alerts = []

    for line in lines:
        event = parse(line)
        if event is None:
            continue
        now, user, ip = event["time"], event["user"], event["ip"]
        failures = [f for f in failures if now - f["time"] <= LONG[0]]

        if event["result"] == "Failed":
            failures.append(event)
            if user in BAD_USERS:
                alerts.append(alert(event, "signature_common_username", "T1110", "low"))
            # v3: basarili giris olmasa da deneme dalgasini bildir (sayac esige ulastiginda bir kez)
            for window, limit in (SHORT, LONG):
                recent = [f for f in failures if now - f["time"] <= window]
                by_user = sum(f["user"] == user for f in recent)
                by_ip = sum(f["ip"] == ip for f in recent)
                if limit in (by_user, by_ip):
                    alerts.append(alert(event, "brute_force_attempt", "T1110", "medium"))
                    break
            continue

        # Basarili giris: hem hesaba hem IP'ye gore say (IP degistirmeye karsi)
        known = ip in baseline.get(user, {}).get("known_ips", [])
        over_limit = False
        for window, limit in (SHORT, LONG):
            recent = [f for f in failures if now - f["time"] <= window]
            by_user = sum(f["user"] == user for f in recent)
            by_ip = sum(f["ip"] == ip for f in recent)
            if max(by_user, by_ip) >= limit:
                alerts.append(alert(event, "success_after_failures", "T1110", "critical"))
                over_limit = True
                break

        # v2: esigin altinda kalsa da yabanci IP + birkac hata birlikte supheli
        total = max(sum(f["user"] == user for f in failures), sum(f["ip"] == ip for f in failures))
        if not over_limit and not known and total >= FEW_FAILURES:
            alerts.append(alert(event, "failures_then_unknown_ip", "T1110", "high"))

        if user in last_login and now - last_login[user] > DORMANT:
            alerts.append(alert(event, "dormant_account_login", "T1078", "critical"))
        if not known:
            alerts.append(alert(event, "unknown_source_ip", "T1133", "medium"))
        if now.hour not in WORK_HOURS:
            alerts.append(alert(event, "off_hours_login", "T1078", "medium"))
        last_login[user] = now

    return alerts


def main():
    parser = argparse.ArgumentParser(description="SSH auth.log tespit araci")
    parser.add_argument("--input", required=True, help="auth.log dosyasi")
    parser.add_argument("--baseline", default=Path(__file__).with_name("baseline.json"), help="hesap gecmisi")
    args = parser.parse_args()

    with open(args.baseline, encoding="utf-8") as f:
        baseline = json.load(f)
    with open(args.input, encoding="utf-8", errors="replace") as f:
        for item in detect(f, baseline):
            print(json.dumps(item, ensure_ascii=False))


if __name__ == "__main__":
    main()
