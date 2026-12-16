# Scripts

Scripts are grouped by where they are meant to run. Do not run the Termux scripts inside the Debian chroot (or vice versa): the paths, tools, and root commands differ.

## Termux scripts (`termux/`)

These run in Termux on the phone, outside the chroot. Some use `su` and Termux-specific commands such as `termux-wake-lock`.

| Script | Purpose |
| --- | --- |
| `termux/start-debian.sh` | Remount `/data` with `suid`, set up bind mounts, write `resolv.conf`, and enter the Debian chroot. Copy to `~/start-debian.sh` in Termux. |
| `termux/stop-debian.sh` | Stop VNC on `:1`, unmount the chroot bind mounts, and release the Termux wake lock. NOTE: unverified in the chat; it may not fully stop the chroot or VNC. |
| `termux/kill-input-forwarding.sh` | Run as root via `su -c` to stop `forward-to-d2.py` and release grabbed input devices. |
| `termux/pulse-init.sh` | Acquire a wake lock and start PulseAudio with a TCP module on `127.0.0.1`. |
| `termux/pulse-stop.sh` | Stop PulseAudio. |

## Debian chroot scripts (`debian-chroot/`)

These run inside the Debian chroot. Copy them into `/usr/local/bin/` (or run them from the chroot) and make them executable with `chmod +x`.

| Script | Purpose |
| --- | --- |
| `debian-chroot/vnc-dual-init.sh` | Start displays `:1` (localhost, phone) and `:2` (LAN, secondary device) with XFCE. |
| `debian-chroot/start-vnc.sh` | Start only display `:1` (`1280x720`, `-localhost yes`) for AVNC on the phone. |
| `debian-chroot/start-vnc-broadcast.sh` | Start only display `:2` (`1024x600`, `-localhost no`) for the secondary device. |
| `debian-chroot/kill-processes.sh` | Stop `forward-to-d2.py`, both VNC displays, and any `Xtigervnc` processes. |
| `debian-chroot/forward-to-d2.sh` | Run `forward-to-d2.py` with root privileges and `DISPLAY=:2`; edit the `XAUTHORITY` path for your Debian user. |
| `debian-chroot/forward-to-d2.py` | Python evdev/xdotool input forwarder (requires `python3-evdev` and `xdotool`). |
| `debian-chroot/on-display-2.sh` | Launch a command on display `:2`, e.g. `on-display-2.sh xfce4-terminal`. |
| `debian-chroot/speaker-test.sh` | Test Debian audio through the PulseAudio server in Termux (`PULSE_SERVER=127.0.0.1`). |
| `debian-chroot/supertux.sh` | Launch SuperTux 2 with SDL on `PULSE_SERVER=127.0.0.1`. |

See [08 - Installing Scripts from This Repository](../docs/08-installing-scripts.md).
