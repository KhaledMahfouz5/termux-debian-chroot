# 03 - VNC Desktop

We use XFCE and TigerVNC (`vncserver` / `Xtigervnc`) inside the Debian `chroot`, and view display `:1` on the phone using AVNC.

## Step 1: Configure VNC Password and Desktop Startup

* **WHERE:** Debian root or Debian user (`khaled`).
* **Command:**

```bash
vncpasswd
```

* **Expected result:** Your VNC password (`<your-vnc-password>`) is saved under `~/.vnc/passwd`. (TODO: author to confirm exact XFCE package list and `~/.vnc/xstartup` contents if not already configured in the rootfs.)
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-6-running-forward-to-d2py-with-sudo-produces-invalid-mit-magic-cookie-1-key).

## Step 2: Start Display `:1` for AVNC on the Phone

* **WHERE:** Debian root or Debian user (`khaled`).
* **Command:**

```bash
vncserver :1 -geometry 1280x720 -depth 16 -localhost yes
```

* **Expected result:** Display `:1` starts at `1280x720` with 16-bit color on `127.0.0.1:5901`.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-1-xrandr-shows-only-one-output-vnc-0-on-xtigervnc).

## Step 3: Connect AVNC on the Phone

* **WHERE:** Phone app (AVNC).
* **Command:**

```text
In AVNC, connect to host 127.0.0.1, port 5901, using <your-vnc-password>.
```

* **Expected result:** The XFCE session on display `:1` appears in AVNC at `1280x720`.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-6-running-forward-to-d2py-with-sudo-produces-invalid-mit-magic-cookie-1-key).
