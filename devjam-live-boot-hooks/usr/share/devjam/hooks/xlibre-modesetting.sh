#!/bin/sh
# Copyright (C) 2022-2026 Bob Rosbag <mail@bobrosbag.nl>
# SPDX-License-Identifier: GPL-3.0-or-later

### XLibre on the free GPU drivers: modesetting on Intel, amdgpu on AMD
# Same OutputClass sections as the devjam-gpu-x11-xlibre-modesetting
# (Intel only here), -amdgpu (TearFree only here) and -asyncflip packages,
# which are not installed in the live image.

mkdir -p /etc/X11/xorg.conf.d

## Files of earlier versions of this hook (images with persistence)

rm -f /etc/X11/xorg.conf.d/20-devjam-modesetting.conf \
	/etc/X11/xorg.conf.d/30-devjam-modesetting-atomic.conf

## Intel: the modesetting driver instead of an installed intel DDX
# TearFree is on by default in the modesetting driver of XLibre.
#
# AMD is left out on purpose: the amdgpu DDX ships 10-amdgpu.conf in
# /usr/share/X11/xorg.conf.d, so XLibre picks amdgpu by itself. A section
# in this file for amdgpu would be read earlier and force modesetting.

mkdir -p /usr/share/X11/xorg.conf.d
cat > /usr/share/X11/xorg.conf.d/05-devjam-modesetting.conf << !
Section "OutputClass"
    Identifier  "devjam modesetting"
    MatchDriver "i915|xe"
    Driver      "modesetting"
EndSection
!

## AMD: TearFree on for all outputs
# The amdgpu DDX defaults to "auto", which is off on a single monitor.

cat > /etc/X11/xorg.conf.d/30-devjam-amdgpu-tearfree.conf << !
Section "OutputClass"
    Identifier  "devjam amdgpu tearfree"
    MatchDriver "amdgpu"
    Option      "TearFree" "true"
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
