# 01 - Prerequisites

This guide assumes a rooted Android phone running Termux, a Debian rootfs placed at `/data/local/debian-chroot`, an optional second Android screen (such as an older tablet), and a USB-OTG keyboard and mouse.

## Step 1: Verify Root Access in Termux

* **WHERE:** Termux on the phone.
* **Command:**

```bash
su -c 'id'
```

* **Expected result:** `uid=0(root) gid=0(root)` is printed.
* **If it fails:** See Problem 2 on [07 - Troubleshooting](07-troubleshooting.md).

## Step 2: Check Termux Packages and Storage Access

* **WHERE:** Termux on the phone.
* **Command:**

```bash
ls -ld /storage/emulated/0/Download
```

* **Expected result:** `/storage/emulated/0/Download` exists and is accessible. (TODO: author to confirm exact initial Termux package installation steps from the start of the chat.)
* **If it fails:** See Problem 4 on [07 - Troubleshooting](07-troubleshooting.md).

## Step 3: Verify the Debian Rootfs Path

* **WHERE:** Termux on the phone (as root via `su -c`).
* **Command:**

```bash
su -c 'ls -la /data/local/debian-chroot'
```

* **Expected result:** Top-level Debian directories (`bin`, `etc`, `home`, `proc`, `root`, `sys`, `usr`, `var`) are listed under `/data/local/debian-chroot`.
* **If it fails:** See Problem 2 [07 - Troubleshooting](07-troubleshooting.md).
