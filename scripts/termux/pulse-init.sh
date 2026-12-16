#!/data/data/com.termux/files/usr/bin/sh
termux-wake-lock
if ! pulseaudio --check 2>/dev/null; then
  pulseaudio --start \
    --load="module-native-protocol-tcp auth-ip-acl=127.0.0.1 auth-anonymous=1" \
    --exit-idle-time=-1
fi
