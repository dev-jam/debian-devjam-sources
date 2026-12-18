# KWin on X11 with the TearFree of the X server, by
# devjam-gpu-x11-xlibre-tearfree-plasma: while KWin composites, the X
# server syncs to vblank, not KWin. Only KWin reads KWIN_* variables, and
# only while it composites, so compositing can be switched on and off as
# usual. Set for the whole session so that KWin gets them however it is
# started (Plasma's classic or systemd startup, kwin_x11 --replace).
# For KWin's EGL backend see /usr/share/drirc.d/50-devjam-kwin.conf.
#
# KWin's own switch: swap interval 0 (GLX backend only).
export KWIN_X11_NO_SYNC_TO_VBLANK=1
# No X11 sync fences between the X server and KWin.
export KWIN_EXPLICIT_SYNC=0
# GLX_INTEL_swap_event on Intel too (GLX backend only; KWin leaves it off
# on Intel).
export KWIN_USE_INTEL_SWAP_EVENT=1
