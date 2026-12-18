#!/bin/sh
# Copyright (C) 2022-2026 Bob Rosbag <mail@bobrosbag.nl>
# SPDX-License-Identifier: GPL-3.0-or-later

### XLibre modesetting
# Same OutputClass sections as the devjam-gpu-x11-xlibre-modesetting,
# -modesetting-atomic and devjam-gpu-x11-xlibre-asyncflip packages, which
# are not installed in the live image.
# TearFree is on by default in the modesetting driver of XLibre.

mkdir -p /etc/X11/xorg.conf.d

## Use the modesetting driver instead of an installed intel or amdgpu DDX
# Written to /usr/share/X11/xorg.conf.d as 05-, like the package: the
# amdgpu DDX ships 10-amdgpu.conf there with Driver "amdgpu", XLibre reads
# that directory before /etc/X11/xorg.conf.d and the first matching
# OutputClass driver claims the GPU. As /etc/X11/xorg.conf.d/20-... the
# amdgpu DDX still won on AMD. The old file is removed (persistence).

rm -f /etc/X11/xorg.conf.d/20-devjam-modesetting.conf
mkdir -p /usr/share/X11/xorg.conf.d
cat > /usr/share/X11/xorg.conf.d/05-devjam-modesetting.conf << !
Section "OutputClass"
    Identifier  "devjam modesetting"
    MatchDriver "i915|xe|amdgpu"
    Driver      "modesetting"
EndSection
!

## Atomic modesetting (default: off)

cat > /etc/X11/xorg.conf.d/30-devjam-modesetting-atomic.conf << !
Section "OutputClass"
    Identifier  "devjam modesetting atomic"
    MatchDriver "i915|xe|amdgpu"
    Option      "Atomic" "true"
EndSection
!

## Async flips on secondary outputs, for mirrored lab displays (default: off)

cat > /etc/X11/xorg.conf.d/30-devjam-asyncflip.conf << !
Section "OutputClass"
    Identifier  "devjam asyncflip"
    MatchDriver "i915|xe|amdgpu"
    Option      "AsyncFlipSecondaries" "true"
EndSection
!
