# 04 - Tablet Second Screen

We use an older Samsung Galaxy Tab 2 3G (`GT-P3100`, `espresso3g`, `1024x600`, Android 4.4.4, OmniROM) running bVNC Free as a second screen on display `:2` (`<phone-IP>:5902`).

## Step 1: Install bVNC Free on the Android 4.4.4 Tablet

* **WHERE:** Tablet (Galaxy Tab 2 3G on Android 4.4.4).
* **Command:**

```text
Install a KitKat-compatible bVNC Free build (v5.9.x is reported in the chat for Android 4.4.4; verify on the releases page) after enabling unknown sources if needed.
```

* **Expected result:** bVNC Free installs and opens on the tablet.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#known-weakness-fast-mouse-lag-and-missing-working-stop-debiansh--unverified-fixes).

## Step 2: Connect the Tablet to the Phone Network

* **WHERE:** Tablet and phone.
* **Command:**

```bash
ip -4 addr show
```

* **Expected result:** Both devices share the same network (such as the phone's Wi-Fi hotspot or USB tethering) and you see the phone's IP address (`<phone-IP>`).
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-1-xrandr-shows-only-one-output-vnc-0-on-xtigervnc).

## Step 3: Connect bVNC Free to Display `:2` and Configure Second-Screen Options

* **WHERE:** Tablet app (bVNC Free).
* **Command:**

```text
Connect to <phone-IP> on port 5902 with <your-vnc-password>, set Color Format to 16-bit color, Scaling to 1:1 (One to One), and enable View Only, Immersive Mode, and Keep Screen Awake.
```

* **Expected result:** Display `:2` appears at `1024x600` in full-screen immersive mode with 1:1 scaling, keeping the screen awake while ignoring touches on the tablet due to View Only mode.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-1-xrandr-shows-only-one-output-vnc-0-on-xtigervnc).

## Step 4: Powering the Tablet Safely with a 10,000 mAh Power Bank

* **WHERE:** Tablet and 5V power bank.
* **Command:**

```text
Inspect the tablet for battery bulging before connecting a 5V 10,000 mAh power bank; avoid leaving an aging battery unattended at 100% charge.
```

* **Expected result:** The tablet receives 5V power without overheating or battery swelling.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#known-weakness-fast-mouse-lag-and-missing-working-stop-debiansh--unverified-fixes).
