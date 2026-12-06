#!/bin/sh
# Copyright (C) 2022-2026 Bob Rosbag <mail@bobrosbag.nl>
# SPDX-License-Identifier: GPL-3.0-or-later

# One file for the compositing setting, the same one that composite-enable
# and composite-disable (devjam-system-config) write; the names used before
# are removed, so that no second file can contradict it.
mkdir -p /etc/X11/xorg.conf.d
rm -f /etc/X11/xorg.conf.d/21-compositing-enabled.conf \
	/etc/X11/xorg.conf.d/21-compositing-disabled.conf

cat > /etc/X11/xorg.conf.d/21-compositing.conf << !
Section "Extensions"
    Option "Composite" "Disable"
EndSection
!
