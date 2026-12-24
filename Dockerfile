FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
    openssh-server openssh-client sshpass rsyslog tzdata \
 && rm -rf /var/lib/apt/lists/* \
 && sed -i '/imklog/d' /etc/rsyslog.conf
# Sadece izole lab icin test hesaplari
RUN useradd -m ayse && echo 'ayse:Lab-Ayse-2026' | chpasswd \
 && useradd -m eski.vpn && echo 'eski.vpn:Lab-Eski-2021' | chpasswd
CMD ["sh", "-c", "mkdir -p /run/sshd && rsyslogd && exec /usr/sbin/sshd -D"]
