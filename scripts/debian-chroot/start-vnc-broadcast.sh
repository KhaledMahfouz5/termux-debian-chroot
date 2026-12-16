vncserver -kill :2 2>/dev/null || true
vncserver :2 -geometry 1024x600 -depth 16 -localhost no
