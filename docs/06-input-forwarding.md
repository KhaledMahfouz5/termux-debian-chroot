# 06 - Input Forwarding

`scripts/debian-chroot/forward-to-d2.py` uses Python `evdev` and `xdotool` to grab keyboard and relative mouse devices (such as USB-OTG devices plugged into the phone) and forward events (including Shift, Ctrl, Alt, and Super, with `keydown` and `keyup` and a `finally` block that ungrabs) to display `:2` while running, keeping input off display `:1`.

Known weakness: because the script runs one `xdotool` subprocess per event, fast mouse movement can lag.

## Step 1: Install `python3-evdev`, `xdotool`, and `forward-to-d2.py`

* **WHERE:** Termux on the phone.
* **Command:**

```bash
REPO="$HOME/termux-debian-chroot"
su -c "install -m 755 $REPO/scripts/debian-chroot/forward-to-d2.py /data/local/debian-chroot/usr/local/bin/forward-to-d2.py"
```

Then, inside Debian:

* **WHERE:** Debian root (`root@localhost:~#`).
* **Command:**

```bash
apt update && apt install -y python3-evdev xdotool
```

* **Expected result:** `python3-evdev` and `xdotool` are installed and `/usr/local/bin/forward-to-d2.py` is executable.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-5-running-forward-to-d2py-as-a-normal-user-fails-to-grab-devices).

## Step 2: Run `forward-to-d2.py` with Root Privileges

* **WHERE:** Debian terminal session (via `sudo` or root).
* **Command:**

```bash
sudo DISPLAY=:2 XAUTHORITY=/home/<your-user>/.Xauthority python3 /usr/local/bin/forward-to-d2.py
```

* **Note:** Replace `<your-user>` with the Debian user that owns the VNC session (or point `XAUTHORITY` to that user's Xauthority file).

* **Expected result:** UNVERIFIED - please report back. In the chat, running `forward-to-d2.py` with `sudo` without extra X11 auth produced `Invalid MIT-MAGIC-COOKIE-1 key` / `Error: Can't open display: (null)` / `Failed creating new xdo instance`, and the `xhost` + `XAUTHORITY` fix was proposed but not confirmed working.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-6-running-forward-to-d2py-with-sudo-produces-invalid-mit-magic-cookie-1-key).

## Step 3: Stop Forwarding from the Termux tty

* **WHERE:** Termux tty on the phone.
* **Command:**

```bash
pkill -TERM -f forward-to-d2.py
```

* **Expected result:** The `forward-to-d2.py` process terminates and releases its input grabs. If you run it from non-root Termux, use `su -c 'pkill -TERM -f forward-to-d2.py'`, or unplug the keyboard/mouse, kill Termux, or reboot the phone if needed.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#known-weakness-fast-mouse-lag-and-missing-working-stop-debiansh--unverified-fixes).
