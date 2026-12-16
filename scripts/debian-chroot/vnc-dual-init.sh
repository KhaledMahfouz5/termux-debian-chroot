#!/bin/sh
set -e

PRIMARY_DISPLAY=":1"
PRIMARY_GEOM="1280x720"
PRIMARY_DEPTH="24"

SECONDARY_DISPLAY=":2"
SECONDARY_GEOM="1024x600"
SECONDARY_DEPTH="16"

# Cleanly stop any prior instances on :1 and :2
vncserver -kill "$PRIMARY_DISPLAY" >/dev/null 2>&1 || true
vncserver -kill "$SECONDARY_DISPLAY" >/dev/null 2>&1 || true

# Start Primary VNC on localhost only (127.0.0.1:5901) for AVNC
vncserver "$PRIMARY_DISPLAY" \
  -geometry "$PRIMARY_GEOM" \
  -depth "$PRIMARY_DEPTH" \
  -localhost yes

# Start Secondary VNC on all interfaces (:5902) for bVNC on the tablet
vncserver "$SECONDARY_DISPLAY" \
  -geometry "$SECONDARY_GEOM" \
  -depth "$SECONDARY_DEPTH" \
  -localhost no

# Launch XFCE on :1 if not already started by xstartup
export DISPLAY="$PRIMARY_DISPLAY"
if ! pgrep -f "xfce4-session" >/dev/null 2>&1; then
  (
    unset SESSION_MANAGER
    unset DBUS_SESSION_BUS_ADDRESS
    exec dbus-launch --exit-with-session startxfce4
  ) >/tmp/xfce-primary.log 2>&1 &
fi

# Launch a lightweight secondary desktop/panel or terminal on :2 so the tablet isn't blank
export DISPLAY="$SECONDARY_DISPLAY"
if ! pgrep -f "xfwm4.*:2" >/dev/null 2>&1; then
  (
    unset SESSION_MANAGER
    unset DBUS_SESSION_BUS_ADDRESS
    exec dbus-launch --exit-with-session startxfce4
  ) >/tmp/xfce-secondary.log 2>&1 &
fi

echo "Primary (:1) listening on 127.0.0.1:5901 ($PRIMARY_GEOM @ ${PRIMARY_DEPTH}-bit)"
echo "Secondary (:2) listening on LAN:5902 ($SECONDARY_GEOM @ ${SECONDARY_DEPTH}-bit)"
ip -4 addr show | awk '/inet / && $2 !~ /^127\./ {print "Phone LAN IP:", $2}'
