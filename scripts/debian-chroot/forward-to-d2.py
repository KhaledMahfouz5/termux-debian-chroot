#!/usr/bin/env python3
import os
import selectors
import signal
import subprocess
import sys
from evdev import InputDevice, ecodes, list_devices

TARGET_DISPLAY = ":2"
running = True
grabbed_devices = []

def cleanup_and_exit(signum=None, frame=None):
    global running
    running = False

signal.signal(signal.SIGINT, cleanup_and_exit)
signal.signal(signal.SIGTERM, cleanup_and_exit)

def xdotool(args):
    subprocess.run(
        ["xdotool"] + args,
        env=dict(os.environ, DISPLAY=TARGET_DISPLAY),
        check=False,
    )

KEY_MAP = {
    ecodes.KEY_ESC: "Escape",
    ecodes.KEY_1: "1", ecodes.KEY_2: "2", ecodes.KEY_3: "3", ecodes.KEY_4: "4",
    ecodes.KEY_5: "5", ecodes.KEY_6: "6", ecodes.KEY_7: "7", ecodes.KEY_8: "8",
    ecodes.KEY_9: "9", ecodes.KEY_0: "0",
    ecodes.KEY_MINUS: "minus", ecodes.KEY_EQUAL: "equal",
    ecodes.KEY_BACKSPACE: "BackSpace", ecodes.KEY_TAB: "Tab",
    ecodes.KEY_Q: "q", ecodes.KEY_W: "w", ecodes.KEY_E: "e", ecodes.KEY_R: "r",
    ecodes.KEY_T: "t", ecodes.KEY_Y: "y", ecodes.KEY_U: "u", ecodes.KEY_I: "i",
    ecodes.KEY_O: "o", ecodes.KEY_P: "p",
    ecodes.KEY_LEFTBRACE: "bracketleft", ecodes.KEY_RIGHTBRACE: "bracketright",
    ecodes.KEY_ENTER: "Return",
    ecodes.KEY_LEFTCTRL: "Control_L",
    ecodes.KEY_RIGHTCTRL: "Control_R",
    ecodes.KEY_LEFTSHIFT: "Shift_L",
    ecodes.KEY_RIGHTSHIFT: "Shift_R",
    ecodes.KEY_LEFTALT: "Alt_L",
    ecodes.KEY_RIGHTALT: "Alt_R",
    ecodes.KEY_LEFTMETA: "Super_L",
    ecodes.KEY_RIGHTMETA: "Super_R",
    ecodes.KEY_A: "a", ecodes.KEY_S: "s", ecodes.KEY_D: "d", ecodes.KEY_F: "f",
    ecodes.KEY_G: "g", ecodes.KEY_H: "h", ecodes.KEY_J: "j", ecodes.KEY_K: "k",
    ecodes.KEY_L: "l", ecodes.KEY_SEMICOLON: "semicolon",
    ecodes.KEY_APOSTROPHE: "apostrophe", ecodes.KEY_GRAVE: "grave",
    ecodes.KEY_BACKSLASH: "backslash",
    ecodes.KEY_Z: "z", ecodes.KEY_X: "x", ecodes.KEY_C: "c", ecodes.KEY_V: "v",
    ecodes.KEY_B: "b", ecodes.KEY_N: "n", ecodes.KEY_M: "m",
    ecodes.KEY_COMMA: "comma", ecodes.KEY_DOT: "period", ecodes.KEY_SLASH: "slash",
    ecodes.KEY_SPACE: "space", ecodes.KEY_CAPSLOCK: "Caps_Lock",
    ecodes.KEY_NUMLOCK: "Num_Lock",
    # Numpad: sent as KP_* keysyms. NumLock state on :2 decides digits vs navigation.
    ecodes.KEY_KP0: "KP_0", ecodes.KEY_KP1: "KP_1", ecodes.KEY_KP2: "KP_2",
    ecodes.KEY_KP3: "KP_3", ecodes.KEY_KP4: "KP_4", ecodes.KEY_KP5: "KP_5",
    ecodes.KEY_KP6: "KP_6", ecodes.KEY_KP7: "KP_7", ecodes.KEY_KP8: "KP_8",
    ecodes.KEY_KP9: "KP_9",
    ecodes.KEY_KPSLASH: "KP_Divide", ecodes.KEY_KPASTERISK: "KP_Multiply",
    ecodes.KEY_KPMINUS: "KP_Subtract", ecodes.KEY_KPPLUS: "KP_Add",
    ecodes.KEY_KPENTER: "KP_Enter", ecodes.KEY_KPDOT: "KP_Decimal",
    ecodes.KEY_KPEQUAL: "KP_Equal", ecodes.KEY_KPCOMMA: "KP_Separator",
    ecodes.KEY_KPLEFTPAREN: "parenleft", ecodes.KEY_KPRIGHTPAREN: "parenright",
    ecodes.KEY_KPPLUSMINUS: "plusminus",
    ecodes.KEY_UP: "Up", ecodes.KEY_DOWN: "Down", ecodes.KEY_LEFT: "Left", ecodes.KEY_RIGHT: "Right",
    ecodes.KEY_HOME: "Home", ecodes.KEY_END: "End",
    ecodes.KEY_PAGEUP: "Prior", ecodes.KEY_PAGEDOWN: "Next",
    ecodes.KEY_INSERT: "Insert", ecodes.KEY_DELETE: "Delete",
}

devices = []
for path in list_devices():
    try:
        dev = InputDevice(path)
        caps = dev.capabilities()
        has_keys = ecodes.EV_KEY in caps and any(
            k in caps[ecodes.EV_KEY] for k in (ecodes.KEY_A, ecodes.KEY_SPACE, ecodes.KEY_ENTER)
        )
        has_rel = ecodes.EV_REL in caps
        if has_keys or has_rel:
            dev.grab()
            grabbed_devices.append(dev)
            devices.append(dev)
            print(f"Grabbed & forwarding {dev.path} ({dev.name}) -> {TARGET_DISPLAY}", flush=True)
    except OSError as exc:
        print(f"Skipped {path}: {exc}", file=sys.stderr, flush=True)

if not devices:
    print("No keyboard or relative mouse devices could be grabbed.", file=sys.stderr)
    sys.exit(1)

sel = selectors.DefaultSelector()
for dev in devices:
    sel.register(dev, selectors.EVENT_READ)

dx, dy = 0, 0
try:
    while running:
        for key, _ in sel.select(timeout=0.2):
            dev = key.fileobj
            try:
                for ev in dev.read():
                    if ev.type == ecodes.EV_REL:
                        if ev.code == ecodes.REL_X:
                            dx += ev.value
                        elif ev.code == ecodes.REL_Y:
                            dy += ev.value
                        elif ev.code == ecodes.REL_WHEEL:
                            xdotool(["click", "4" if ev.value > 0 else "5"])
                    elif ev.type == ecodes.EV_KEY:
                        if ev.code == ecodes.BTN_LEFT:
                            xdotool(["mousedown" if ev.value else "mouseup", "1"])
                        elif ev.code == ecodes.BTN_RIGHT:
                            xdotool(["mousedown" if ev.value else "mouseup", "3"])
                        elif ev.code == ecodes.BTN_MIDDLE:
                            xdotool(["mousedown" if ev.value else "mouseup", "2"])
                        elif ev.code in KEY_MAP:
                            keysym = KEY_MAP[ev.code]
                            if ev.value == 1:      # key down
                                xdotool(["keydown", keysym])
                            elif ev.value == 0:    # key up
                                xdotool(["keyup", keysym])
                            # ev.value == 2 (auto-repeat) is handled natively by X11/target
                    elif ev.type == ecodes.EV_SYN and ev.code == ecodes.SYN_REPORT:
                        if dx != 0 or dy != 0:
                            xdotool(["mousemove_relative", "--", str(dx), str(dy)])
                            dx, dy = 0, 0
            except OSError:
                continue
finally:
    for dev in grabbed_devices:
        try:
            sel.unregister(dev)
        except Exception:
            pass
        try:
            dev.ungrab()
        except OSError:
            pass
        try:
            dev.close()
        except OSError:
            pass
    print("Released grabs and stopped forwarding to :2.", flush=True)
