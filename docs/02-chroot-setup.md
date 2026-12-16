# 02 - Chroot Setup

We run Debian inside `/data/local/debian-chroot` using a startup script in Termux (`~/start-debian.sh`) that acquires a wake lock, remounts `/data` with `suid`, bind-mounts required virtual and storage filesystems, sets `/etc/resolv.conf`, and enters the `chroot`.

Note: If you run `~/start-debian.sh` you may see `-bash: cannot set terminal process group ...: Inappropriate ioctl for device` and `-bash: no job control in this shell`. Those are harmless warnings in this non-PTY `chroot` shell.

## Step 1: Install `~/start-debian.sh` in Termux

* **WHERE:** Termux on the phone.
* **Command:**

```bash
cp ~/termux-debian-chroot/scripts/termux/start-debian.sh ~/start-debian.sh
chmod +x ~/start-debian.sh
```

* **Expected result:** `~/start-debian.sh` is installed from the repo and executable (`-rwxr-xr-x`).
* **If it fails:** See Problem 2 on [07 - Troubleshooting](07-troubleshooting.md).

## Step 2: Enter the Debian Chroot

* **WHERE:** Termux on the phone.
* **Command:**

```bash
~/start-debian.sh
```

* **Expected result:** The shell enters the Debian `chroot` with a `root@localhost:~#` prompt (possibly accompanied by the harmless job-control warning).
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-4-bash-cannot-set-terminal-process-group-no-job-control-in-this-shell).

## Step 3: Enable `sudo` for Your User

* **WHERE:** Debian root (`root@localhost:~#`).
* **Command:**

```bash
chmod 4755 /usr/bin/sudo
echo "<your-user> ALL=(ALL:ALL) NOPASSWD:ALL" > /etc/sudoers.d/<your-user>
chmod 0440 /etc/sudoers.d/<your-user>
visudo -c
```

* **Expected result:** `visudo -c` reports that `/etc/sudoers` and `/etc/sudoers.d/<your-user>` are parsed OK. Replace `<your-user>` with your Debian username.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-2-sudo-effective-uid-is-not-0-is-usrbinsudo-on-a-file-system-with-the-nosuid-option-set) and [07 - Troubleshooting](07-troubleshooting.md#problem-3-sudo-a-terminal-is-required-to-read-the-password).

## Step 4: Logout and Chroot Teardown Scripts (TODO)

* **WHERE:** Termux / Debian.
* **Command:**

```text
TODO: author to confirm (in the chat, ~/stop-debian.sh did not stop the chroot or VNC server, and separate logout and chroot teardown scripts were requested).
```

* **Expected result:** TODO: author to confirm.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#known-weakness-fast-mouse-lag-and-missing-working-stop-debiansh--unverified-fixes).
