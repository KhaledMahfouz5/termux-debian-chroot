#!/data/data/com.termux/files/usr/bin/sh
su -c '
ROOTFS="/data/local/debian-chroot"
chroot "$ROOTFS" /usr/bin/vncserver -kill :1 2>/dev/null || true
umount -l "$ROOTFS/mnt/downloads" 2>/dev/null || true
umount -l "$ROOTFS/dev/shm" 2>/dev/null || true
umount -l "$ROOTFS/dev/pts" 2>/dev/null || true
umount -l "$ROOTFS/dev" 2>/dev/null || true
umount -l "$ROOTFS/proc" 2>/dev/null || true
umount -l "$ROOTFS/sys" 2>/dev/null || true
'
termux-wake-unlock
