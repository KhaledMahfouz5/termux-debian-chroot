# 05 - Dual Display and `xrandr`

In this setup, display `:1` (`1280x720` on `127.0.0.1:5901`) is used for AVNC on the phone and display `:2` (`1024x600` on `<phone-IP>:5902`) is used for AVNC on the secondary device.

Why we do not get a true single extended desktop via `xrandr --right-of`: `Xtigervnc` exposes only a single output (`VNC-0`) per server instance, and `:1` and `:2` are two separate X servers. A true single extended desktop across two screens on one X server would require an approach such as `Xorg` with `xf86-video-dummy` or a similar setup.

## Step 1: Install `scripts/vnc-dual-init.sh` and `scripts/on-tab`

* **WHERE:** Debian root (`root@localhost:~#`).
* **Command:**

```bash
cp /mnt/downloads/vnc-dual-init.sh /usr/local/bin/vnc-dual-init.sh
cp /mnt/downloads/on-tab /usr/local/bin/on-tab
chmod +x /usr/local/bin/vnc-dual-init.sh /usr/local/bin/on-tab
```

* **Expected result:** Both `/usr/local/bin/vnc-dual-init.sh` and `/usr/local/bin/on-tab` exist and are executable.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-2-sudo-effective-uid-is-not-0-is-usrbinsudo-on-a-file-system-with-the-nosuid-option-set).

## Step 2: Run `/usr/local/bin/vnc-dual-init.sh`

* **WHERE:** Debian root or Debian user (`khaled`).
* **Command:**

```bash
/usr/local/bin/vnc-dual-init.sh
```

* **Expected result:** Display `:1` (`1280x720`, `-localhost yes`) and display `:2` (`1024x600`, `-localhost no`) start and print their readiness messages.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-1-xrandr-shows-only-one-output-vnc-0-on-xtigervnc).

## Step 3: Launch an Application on Display `:2` Using `on-tab`

* **WHERE:** Debian terminal session.
* **Command:**

```bash
on-tab xfce4-terminal
```

* **Expected result:** A terminal window opens on display `:2` (the secondary device's screen).
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-1-xrandr-shows-only-one-output-vnc-0-on-xtigervnc).
