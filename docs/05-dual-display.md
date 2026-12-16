# 05 - Dual Display and `xrandr`

In this setup, display `:1` (`1280x720` on `127.0.0.1:5901`) is used for AVNC on the phone and display `:2` (`1024x600` on `<phone-IP>:5902`) is used for AVNC on the secondary device.

Why we do not get a true single extended desktop via `xrandr --right-of`: `Xtigervnc` exposes only a single output (`VNC-0`) per server instance, and `:1` and `:2` are two separate X servers. A true single extended desktop across two screens on one X server would require an approach such as `Xorg` with `xf86-video-dummy` or a similar setup.

## Step 1: Install `scripts/debian-chroot/vnc-dual-init.sh` and `scripts/debian-chroot/on-display-2.sh`

* **WHERE:** Termux on the phone.
* **Command:**

```bash
REPO="$HOME/termux-debian-chroot"
su -c "install -m 755 $REPO/scripts/debian-chroot/vnc-dual-init.sh /data/local/debian-chroot/usr/local/bin/vnc-dual-init.sh"
su -c "install -m 755 $REPO/scripts/debian-chroot/on-display-2.sh /data/local/debian-chroot/usr/local/bin/on-display-2.sh"
```

* **Expected result:** `/data/local/debian-chroot/usr/local/bin/vnc-dual-init.sh` and `/data/local/debian-chroot/usr/local/bin/on-display-2.sh` exist and are executable (visible as `/usr/local/bin/...` inside Debian).
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-2-sudo-effective-uid-is-not-0-is-usrbinsudo-on-a-file-system-with-the-nosuid-option-set).

## Step 2: Run `/usr/local/bin/vnc-dual-init.sh`

* **WHERE:** Debian root or your Debian user.
* **Command:**

```bash
/usr/local/bin/vnc-dual-init.sh
```

* **Expected result:** Display `:1` (`1280x720`, `-localhost yes`) and display `:2` (`1024x600`, `-localhost no`) start and print their readiness messages.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-1-xrandr-shows-only-one-output-vnc-0-on-xtigervnc).

## Step 3: Launch an Application on Display `:2` Using `on-display-2.sh`

* **WHERE:** Debian terminal session.
* **Command:**

```bash
on-display-2.sh xfce4-terminal
```

* **Expected result:** A terminal window opens on display `:2` (the secondary device's screen).
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-1-xrandr-shows-only-one-output-vnc-0-on-xtigervnc).
