# KWin on X11 composites with EGL instead of GLX, by devjam-gpu-x11-kwin-egl.
# Only KWin reads KWIN_OPENGL_INTERFACE, and only while it composites. Set
# for the whole session so that KWin gets it however it is started
# (Plasma's classic or systemd startup, kwin_x11 --replace).
export KWIN_OPENGL_INTERFACE=egl
