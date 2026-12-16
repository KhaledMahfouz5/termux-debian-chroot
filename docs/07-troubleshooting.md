# 07 - Troubleshooting

## Problem 1: `xrandr` shows only one output (`VNC-0`) on `Xtigervnc`

* **Symptom / exact error:** `xrandr` shows `Screen 0: minimum 32 x 32, current 2304 x 720, maximum 32768 x 32768` and only `VNC-0 connected 1280x720+0+0 0mm x 0mm`, so `xrandr --right-of` cannot create a real second monitor.
* **Cause:** `Xtigervnc` exposes one `VNC-0` output per X server instance, and `:1` and `:2` are separate X servers. A true single extended desktop would require `Xorg` with `xf86-video-dummy` or a similar approach.
* **Fix:** Use `scripts/debian-chroot/vnc-dual-init.sh` to run `:1` (`1280x720`) for AVNC on the phone and `:2` (`1024x600`) for the secondary device, and launch apps on `:2` with `scripts/debian-chroot/on-display-2.sh` (`DISPLAY=:2`).
* **Verification:** `on-display-2.sh xfce4-terminal` opens a window on display `:2` on the secondary device.

## Problem 2: `sudo: effective uid is not 0, is /usr/bin/sudo on a file system with the 'nosuid' option set...`

* **Symptom / exact error:** `sudo: effective uid is not 0, is /usr/bin/sudo on a file system with the 'nosuid' option set or an NFS file system without root privileges?`
* **Cause:** `/data` is mounted with `nosuid`, ignoring the setuid bit on `/usr/bin/sudo` inside `/data/local/debian-chroot`.
* **Fix:** Ensure `scripts/termux/start-debian.sh` runs `mount -o remount,suid /data` and run `chmod 4755 /usr/bin/sudo` inside the chroot.
* **Verification:** `su -c 'mount | grep " /data "'` in Termux shows `suid`, and `/usr/bin/sudo` has mode `4755`.

## Problem 3: `sudo: a terminal is required to read the password...`

* **Symptom / exact error:** `sudo: a terminal is required to read the password; either use the -S option to read from standard input or configure an askpass helper` / `sudo: a password is required`
* **Cause:** The `chroot` shell lacks a controlling PTY or requires a password without a terminal prompt.
* **Fix:** Add a `NOPASSWD` drop-in file in `/etc/sudoers.d/` and validate with `visudo -c`, or allocate a PTY using `script -q /dev/null -c "su - <user>"`.
* **Verification:** `visudo -c` passes and `sudo` runs without asking for a password or terminal.

## Problem 4: `bash: cannot set terminal process group... no job control in this shell`

* **Symptom / exact error:** `-bash: cannot set terminal process group (29620): Inappropriate ioctl for device` and `-bash: no job control in this shell`
* **Cause:** The shell inside the `chroot` does not have a controlling terminal (`ioctl` on job control fails). This is a harmless warning in this setup.
* **Fix:** No fix is required for normal command execution; if you need a PTY, use `script -q /dev/null -c "su - <user>"`.
* **Verification:** Commands still execute normally in the shell.

## Problem 5: Running `forward-to-d2.py` as a normal user fails to grab devices

* **Symptom / exact error:** `No keyboard or relative mouse devices could be grabbed.`
* **Cause:** Reading and grabbing `/dev/input/event*` devices requires root privileges.
* **Fix:** Run `scripts/debian-chroot/forward-to-d2.py` with `sudo` or as root.
* **Verification:** `forward-to-d2.py` reports grabbing the keyboard and mouse `/dev/input/event*` nodes instead of printing that no devices could be grabbed.

## Problem 6: Running `forward-to-d2.py` with `sudo` produces `Invalid MIT-MAGIC-COOKIE-1 key`

* **Symptom / exact error:** Endless `Invalid MIT-MAGIC-COOKIE-1 key` / `Error: Can't open display: (null)` / `Failed creating new xdo instance`
* **Cause:** Running with `sudo` drops or does not pass `DISPLAY` and `XAUTHORITY` to `xdotool`.
* **Fix:** UNVERIFIED - please report back. In the chat, we proposed running `DISPLAY=:2 xhost +SI:localuser:root` on `:2` and launching with `sudo DISPLAY=:2 XAUTHORITY=/home/<user>/.Xauthority python3 /usr/local/bin/forward-to-d2.py`, but this fix was never confirmed working in the chat.
* **Verification:** UNVERIFIED - please report back whether `xdotool` connects to `:2` without `Invalid MIT-MAGIC-COOKIE-1 key` or `Can't open display: (null)`.

