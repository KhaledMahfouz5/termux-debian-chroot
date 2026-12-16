# Termux Chroot Dual-VNC Setup

This guide documents a way to run a Debian `chroot` environment on a rooted Android phone and extend it with a second VNC display on another Android device, using one USB-OTG keyboard and mouse plugged into the phone to drive display `:2` while the forwarder script runs.

## Features

* Run a Debian `chroot` from a rooted Android phone via Termux (`~/start-debian.sh`) with `/data` remounted with `suid` so `sudo` can work.
* Run an XFCE desktop over TigerVNC inside the Debian `chroot`.
* View display `:1` (`1280x720`, port `5901`) on the phone using AVNC.
* View display `:2` (`1024x600`, port `5902`) on a secondary Android device using AVNC.
* Forward USB-OTG keyboard and mouse input (including Shift, Ctrl, Alt, and Super) from the phone to display `:2` while grabbing the input devices so display `:1` does not receive those inputs while `scripts/debian-chroot/forward-to-d2.py` is running.
* Route Debian audio over TCP to a PulseAudio server running in Termux (`127.0.0.1:4713`).

## Hardware and Software Requirements

| Component | Requirement | Notes |
| --- | --- | --- |
| Primary host device | Rooted Android phone with Termux | Any rooted Android device with Termux should work |
| Linux environment | Debian `chroot` at `/data/local/debian-chroot` | Entered with `su -c` and bind mounts |
| Desktop and VNC server | XFCE and TigerVNC (`Xtigervnc` / `vncserver`) | Runs inside Debian `chroot` |
| Phone VNC client | AVNC (or any VNC viewer) | Connects to `127.0.0.1:5901` (display `:1`) |
| Secondary display device (optional) | Another Android device | Any Android device with a VNC viewer should work |
| Secondary VNC client | AVNC (or any VNC viewer) | Connects to `<phone-IP>:5902` (display `:2`) |
| Input forwarding tools | `python3-evdev` and `xdotool` | Used by `scripts/debian-chroot/forward-to-d2.py` |

## VNC Viewer

This guide uses [AVNC](https://github.com/gujjwal00/avnc) as the VNC viewer example (any VNC viewer should work).

[<img src="https://fdroid.gitlab.io/artwork/badge/get-it-on.png" alt="Get it on F-Droid" height="80">](https://f-droid.org/packages/com.gaurav.avnc/)
[<img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" alt="Get it on Play Store" height="80">](https://play.google.com/store/apps/details?id=com.gaurav.avnc)

## Known Limitations

* **No true single-server extended desktop with `xrandr --right-of`:** `Xtigervnc` exposes a single output (`VNC-0`) per server instance. Display `:1` and display `:2` are two separate X servers rather than two monitor outputs on one unified desktop. A true single extended desktop would require an approach such as `Xorg` with `xf86-video-dummy` or a similar setup.
* **Subprocess lag on fast mouse movement:** `scripts/debian-chroot/forward-to-d2.py` invokes `xdotool` per event, which can lag during fast mouse movement.

## Quick Start

1. Prepare a rooted Android phone with Termux installed and a Debian rootfs at `/data/local/debian-chroot`. Download a rootfs from the [Linux Containers image index](https://images.linuxcontainers.org/images/debian/bookworm/arm64/default/) (pick the newest date folder, since there is no stable `current` URL), then extract it (see `docs/01-prerequisites.md` and `docs/02-chroot-setup.md`).
2. Clone this repository in Termux with `git clone https://github.com/KhaledMahfouz5/termux-debian-chroot.git ~/termux-debian-chroot` and install the scripts (see `docs/08-installing-scripts.md`).
3. Copy `scripts/termux/start-debian.sh` from your clone to `~/start-debian.sh` in Termux and make it executable with `chmod +x ~/start-debian.sh`.
4. Run `~/start-debian.sh` in Termux to remount `/data` with `suid`, set up bind mounts, and enter the Debian `chroot`.
5. Inside Debian, configure XFCE and TigerVNC with your VNC password (see `docs/03-vnc-desktop.md`).
6. Install `scripts/debian-chroot/vnc-dual-init.sh` and `scripts/debian-chroot/on-display-2.sh` from your clone into `/usr/local/bin/` inside Debian (see `docs/08-installing-scripts.md`) and run `/usr/local/bin/vnc-dual-init.sh` to start `:1` (`1280x720`, `127.0.0.1:5901`) and `:2` (`1024x600`, `<phone-IP>:5902`).
7. Connect AVNC on the phone to `127.0.0.1:5901` for display `:1`.
8. Connect AVNC on the secondary device to `<phone-IP>:5902` for display `:2` (see `docs/04-tablet-second-screen.md`).
9. Install `python3-evdev` and `xdotool` inside Debian and install `scripts/debian-chroot/forward-to-d2.py` from your clone into `/usr/local/bin/forward-to-d2.py`.
10. Plug your keyboard and mouse into the phone (OTG) and run `forward-to-d2.py` (see `docs/06-input-forwarding.md` and `docs/07-troubleshooting.md` for `sudo` and `XAUTHORITY` details).
11. Stop forwarding from the Termux tty with `pkill -TERM -f forward-to-d2.py` (or `su -c 'pkill -TERM -f forward-to-d2.py'`), or unplug the input devices / kill Termux / reboot if needed.

## Documentation

* [01 - Prerequisites](docs/01-prerequisites.md)
* [02 - Chroot Setup](docs/02-chroot-setup.md)
* [03 - VNC Desktop](docs/03-vnc-desktop.md)
* [04 - Secondary Device Screen](docs/04-tablet-second-screen.md)
* [05 - Dual Display and `xrandr`](docs/05-dual-display.md)
* [06 - Input Forwarding](docs/06-input-forwarding.md)
* [07 - Troubleshooting](docs/07-troubleshooting.md)
* [08 - Installing Scripts from This Repository](docs/08-installing-scripts.md)
* [Scripts (Termux vs Debian chroot)](scripts/README.md)

## Security Notes

* **Remounting `/data` with `suid`:** Enabling `suid` on `/data` allows setuid binaries inside the chroot to honor their setuid bit. Only do this on a device you control and understand the risk of setuid binaries on a rooted system.
* **`NOPASSWD` `sudo`:** Configuring a `NOPASSWD` entry in `/etc/sudoers.d/` lets the user run `sudo` commands without entering a password. Use it only for your intended local setup and validate files with `visudo -c`.
* **Exposing VNC with `-localhost no`:** Starting display `:2` with `-localhost no` allows VNC connections over the local network interface instead of loopback only. Use `<your-vnc-password>` (a strong VNC password) and connect only on trusted networks such as your own hotspot or local link.
* **Exclusive input grab (`dev.grab()`):** While `forward-to-d2.py` runs, it grabs keyboard and mouse input devices so display `:1` does not receive them. Always keep a way to regain control: stop it from the Termux tty with `pkill -TERM -f forward-to-d2.py` (or `su -c 'pkill -TERM -f forward-to-d2.py'`), unplug the USB keyboard/mouse, kill Termux, or reboot the phone in the worst case.
* **Root risks:** Root access on Android and root inside a `chroot` can affect system stability, permissions, and security. Double-check `mount`, `rm`, and `kill` commands before running them.

