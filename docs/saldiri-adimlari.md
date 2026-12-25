# Saldırı adımları (yalnızca izole lab)

Komutlar proje klasöründe, PowerShell'de çalıştırılır.

## 1. Lab'ı başlat

    docker compose up -d --build

## 2. Parola denemesi (T1110)

    1..5 | ForEach-Object { docker compose exec attacker sshpass -p yanlis ssh -o StrictHostKeyChecking=no eski.vpn@172.30.0.10 whoami }

## 3. Ele geçirilen parolayla giriş (T1078, T1133)

    docker compose exec attacker sshpass -p Lab-Eski-2021 ssh -o StrictHostKeyChecking=no eski.vpn@172.30.0.10 whoami

## 4. Merkezi log sunucusundaki kayıtlarda tespit

    python src/detector.py --input logs/auth.log
