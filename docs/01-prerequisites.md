# 01 - Prerequisites

This guide assumes a rooted Android device running Termux, a Debian rootfs placed at `/data/local/debian-chroot`, an optional second Android device for a second screen, and a USB-OTG keyboard and mouse.

## Step 1: Download a Debian Rootfs (Future-Proof)

* **WHERE:** Termux on the phone (or any machine you use to download the file).
* **Command:**

```bash
# 1) Open the image index and pick the newest date folder:
#    https://images.linuxcontainers.org/images/debian/bookworm/arm64/default/
# 2) Download rootfs.tar.xz from that folder. Example (replace <date> with the latest folder name):
curl -fLO "https://images.linuxcontainers.org/images/debian/bookworm/arm64/default/<date>/rootfs.tar.xz"
```

* **Expected result:** You have a `rootfs.tar.xz` file for the Debian release/architecture you chose.
* **Notes / If it fails:**
  * The date-named folders change over time (no stable `current` URL). Always pick the newest folder from the index so the guide keeps working in the future.
  * Replace `bookworm` and `arm64` if you want a different Debian release or your device uses a different architecture (for example `armhf`).
  * Example used when this guide was written: `https://images.linuxcontainers.org/images/debian/bookworm/arm64/default/20261213_05%3A24/rootfs.tar.xz` (may be gone later; use the latest date instead).

## Step 2: Extract the Rootfs to `/data/local/debian-chroot`

* **WHERE:** Termux on the phone (as root via `su -c`).
* **Command:**

```bash
su -c 'mkdir -p /data/local/debian-chroot'
su -c 'tar -xJf /sdcard/Download/rootfs.tar.xz -C /data/local/debian-chroot'
```

* **Expected result:** The Debian root filesystem is extracted under `/data/local/debian-chroot`. Adjust the `rootfs.tar.xz` path if you downloaded it elsewhere.
* **If it fails:** See Problem 2 on [07 - Troubleshooting](07-troubleshooting.md).

## Step 3: Verify Root Access in Termux

* **WHERE:** Termux on the phone.
* **Command:**

```bash
su -c 'id'
```

* **Expected result:** `uid=0(root) gid=0(root)` is printed.
* **If it fails:** See Problem 2 on [07 - Troubleshooting](07-troubleshooting.md).

## Step 4: Check Termux Packages and Storage Access

* **WHERE:** Termux on the phone.
* **Command:**

```bash
ls -ld /storage/emulated/0/Download
```

* **Expected result:** `/storage/emulated/0/Download` exists and is accessible. (TODO: author to confirm exact initial Termux package installation steps from the start of the chat.)
* **If it fails:** See Problem 4 on [07 - Troubleshooting](07-troubleshooting.md).

## Step 5: Verify the Debian Rootfs Path

* **WHERE:** Termux on the phone (as root via `su -c`).
* **Command:**

```bash
su -c 'ls -la /data/local/debian-chroot'
```

* **Expected result:** Top-level Debian directories (`bin`, `etc`, `home`, `proc`, `root`, `sys`, `usr`, `var`) are listed under `/data/local/debian-chroot`.
* **If it fails:** See Problem 2 [07 - Troubleshooting](07-troubleshooting.md).
