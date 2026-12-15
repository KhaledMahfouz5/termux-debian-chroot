# 04 - Secondary Device Screen

Use a secondary Android device as a second screen by connecting a VNC client to display `:2` (`<phone-IP>:5902`). Any Android device with a VNC viewer should work.

## Step 1: Install a VNC Viewer on the Secondary Device

* **WHERE:** Secondary Android device.
* **Command:**

```text
Install a VNC viewer app. AVNC is a good option: https://github.com/gujjwal00/avnc
```

* **Links (AVNC):**

[<img src="https://fdroid.gitlab.io/artwork/badge/get-it-on.png" alt="Get it on F-Droid" height="80">](https://f-droid.org/packages/com.gaurav.avnc/)
[<img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" alt="Get it on Play Store" height="80">](https://play.google.com/store/apps/details?id=com.gaurav.avnc)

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

## Step 4: Powering the Secondary Device Safely

* **WHERE:** Secondary device and power source.
* **Command:**

```text
If the secondary device uses an old or worn battery, inspect it for swelling before leaving it on charge. Avoid leaving aging batteries unattended at 100% charge.
```

* **Expected result:** The secondary device stays powered without overheating or battery swelling.
* **If it fails:** See [07 - Troubleshooting](07-troubleshooting.md#known-weakness-fast-mouse-lag-and-missing-working-stop-debiansh--unverified-fixes).
