#!/data/data/com.termux/files/usr/bin/sh
termux-wake-lock
su -c '
mount -o remount,suid /data
ROOTFS="/data/local/debian-chroot"
mkdir -p /dev/shm "$ROOTFS/dev/shm" "$ROOTFS/mnt/downloads"
mountpoint -q /dev/shm || mount -t tmpfs -o size=512M,mode=1777 tmpfs /dev/shm
mountpoint -q "$ROOTFS/dev" || mount --bind /dev "$ROOTFS/dev"
mountpoint -q "$ROOTFS/dev/pts" || mount --bind /dev/pts "$ROOTFS/dev/pts"
mountpoint -q "$ROOTFS/dev/shm" || mount --bind /dev/shm "$ROOTFS/dev/shm"
mountpoint -q "$ROOTFS/proc" || mount --bind /proc "$ROOTFS/proc"
mountpoint -q "$ROOTFS/sys" || mount --bind /sys "$ROOTFS/sys"
mountpoint -q "$ROOTFS/mnt/downloads" || mount --bind /storage/emulated/0/Download "$ROOTFS/mnt/downloads"
rm -f "$ROOTFS/etc/resolv.conf"
printf "nameserver 1.1.1.1\n" > "$ROOTFS/etc/resolv.conf"
chroot "$ROOTFS" /bin/su - root
'
