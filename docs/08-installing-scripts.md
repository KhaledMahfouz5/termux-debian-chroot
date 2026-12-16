# 08 - Installing Scripts from This Repository

All scripts used in this guide are versioned in this repository under `scripts/`.

The scripts are grouped by where they must run:

* `scripts/termux/` — run in Termux on the phone (outside the chroot).
* `scripts/debian-chroot/` — run inside the Debian chroot.

See [Scripts (Termux vs Debian chroot)](../scripts/README.md) for the purpose of each file.

## Step 1: Clone (or Update) This Repository in Termux

* **WHERE:** Termux on the phone.
* **Command:**

```bash
pkg install -y git
git clone https://github.com/KhaledMahfouz5/termux-debian-chroot.git ~/termux-debian-chroot
```

If you already cloned it, update it instead:

```bash
cd ~/termux-debian-chroot && git pull
```

* **Expected result:** `~/termux-debian-chroot/scripts/termux/` and `~/termux-debian-chroot/scripts/debian-chroot/` exist.
* **If it fails:** Check your network connection and that `git` is installed (`pkg install -y git`).

## Step 2: Install the Termux Scripts

* **WHERE:** Termux on the phone.
* **Command:**

```bash
cp ~/termux-debian-chroot/scripts/termux/*.sh ~/
chmod +x ~/start-debian.sh ~/stop-debian.sh ~/kill-input-forwarding.sh ~/pulse-init.sh ~/pulse-stop.sh
```

* **Expected result:** `~/start-debian.sh`, `~/stop-debian.sh`, `~/kill-input-forwarding.sh`, `~/pulse-init.sh`, and `~/pulse-stop.sh` exist and are executable.
* **If it fails:** Make sure you cloned the repo to `~/termux-debian-chroot` (Step 1) and that you are in Termux, not in the chroot.

## Step 3: Install the Debian Chroot Scripts

* **WHERE:** Termux on the phone.
* **Command:**

```bash
REPO="$HOME/termux-debian-chroot"
su -c 'install -d /data/local/debian-chroot/usr/local/bin'
su -c "install -m 755 $REPO/scripts/debian-chroot/forward-to-d2.py /data/local/debian-chroot/usr/local/bin/forward-to-d2.py"
su -c "install -m 755 $REPO/scripts/debian-chroot/vnc-dual-init.sh /data/local/debian-chroot/usr/local/bin/vnc-dual-init.sh"
su -c "install -m 755 $REPO/scripts/debian-chroot/on-display-2.sh /data/local/debian-chroot/usr/local/bin/on-display-2.sh"
su -c "install -m 755 $REPO/scripts/debian-chroot/forward-to-d2.sh /data/local/debian-chroot/usr/local/bin/forward-to-d2.sh"
su -c "install -m 755 $REPO/scripts/debian-chroot/kill-processes.sh /data/local/debian-chroot/usr/local/bin/kill-processes.sh"
su -c "install -m 755 $REPO/scripts/debian-chroot/start-vnc.sh /data/local/debian-chroot/usr/local/bin/start-vnc.sh"
su -c "install -m 755 $REPO/scripts/debian-chroot/start-vnc-broadcast.sh /data/local/debian-chroot/usr/local/bin/start-vnc-broadcast.sh"
su -c "install -m 755 $REPO/scripts/debian-chroot/speaker-test.sh /data/local/debian-chroot/usr/local/bin/speaker-test.sh"
su -c "install -m 755 $REPO/scripts/debian-chroot/supertux.sh /data/local/debian-chroot/usr/local/bin/supertux.sh"
```

* **Expected result:** All scripts from `scripts/debian-chroot/` exist and are executable under `/data/local/debian-chroot/usr/local/bin/` (visible as `/usr/local/bin/` inside Debian): `forward-to-d2.py`, `vnc-dual-init.sh`, `on-display-2.sh`, `forward-to-d2.sh`, `kill-processes.sh`, `start-vnc.sh`, `start-vnc-broadcast.sh`, `speaker-test.sh`, and `supertux.sh`.
* **If it fails:** Check that the repo is cloned at `~/termux-debian-chroot` and that `su -c 'id'` reports root.

## Step 4: Updating

After pulling changes in the repo (Step 1), re-run Step 2 and Step 3.
