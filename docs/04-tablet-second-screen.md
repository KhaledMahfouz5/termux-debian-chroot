# 04 - Tablet Second Screen

Use a secondary Android device as a second screen by connecting a VNC client to display `:2` (`<phone-IP>:5902`). This setup was tested with a Samsung Galaxy Tab 2 3G (`GT-P3100`, `espresso3g`, `1024x600`, Android 4.4.4, OmniROM), but any Android device with a VNC client should work.

## Step 1: Install a VNC Viewer on the Secondary Device

* **WHERE:** Secondary Android device.
* **Command:**

```text
Install a VNC viewer app (AVNC is recommended).
```

* **Expected result:** The VNC viewer installs and opens on the secondary device.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#known-weakness-fast-mouse-lag-and-missing-working-stop-debiansh--unverified-fixes).

## Step 2: Connect the Secondary Device to the Phone Network

* **WHERE:** Secondary device and phone.
* **Command:**

```bash
ip -4 addr show
```

* **Expected result:** Both devices share the same network (such as the phone's Wi-Fi hotspot or USB tethering) and you see the phone's IP address (`<phone-IP>`).
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-1-xrandr-shows-only-one-output-vnc-0-on-xtigervnc).

## Step 3: Connect to Display `:2`

* **WHERE:** VNC viewer app on the secondary device.
* **Command:**

```text
Connect to <phone-IP> on port 5902 with <your-vnc-password>.
```

* **Expected result:** Display `:2` appears on the secondary device (1024x600 in this setup).
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#problem-1-xrandr-shows-only-one-output-vnc-0-on-xtigervnc).

## Step 4: Powering the Tablet Safely with a 10,000 mAh Power Bank

* **WHERE:** Tablet and 5V power bank.
* **Command:**

```text
Inspect the tablet for battery bulging before connecting a 5V 10,000 mAh power bank; avoid leaving an aging battery unattended at 100% charge.
```

* **Expected result:** The tablet receives 5V power without overheating or battery swelling.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#known-weakness-fast-mouse-lag-and-missing-working-stop-debiansh--unverified-fixes).
