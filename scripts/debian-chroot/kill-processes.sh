pkill -TERM -f forward-to-d2.py 2>/dev/null || true
vncserver -kill :1 2>/dev/null || true
vncserver -kill :2 2>/dev/null || true
pkill -TERM -f Xtigervnc 2>/dev/null || true
