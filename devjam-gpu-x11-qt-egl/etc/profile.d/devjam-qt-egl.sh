# Qt and GStreamer on X11 use EGL instead of GLX, by devjam-gpu-x11-qt-egl.
# Session-wide: every program started in the session gets these.
#
# Qt's XCB platform plugin makes its OpenGL contexts with EGL (Qt Quick,
# QOpenGLWidget, the compositor of Qt WebEngine).
export QT_XCB_GL_INTEGRATION=xcb_egl
# GStreamer's GL elements use EGL as well.
export GST_GL_PLATFORM=egl
# Qt WebEngine (Chromium) then needs ANGLE's EGL backend: with its default
# GL backend it aborts under xcb_egl ("eglMakeCurrent failed: 3002"), and
# ANGLE on Vulkan crashed on an AMD Radeon 780M. gl-egl was tested with
# OpenSesame on Intel (Raptor Lake-S) and AMD (Radeon 780M), 2026-12-18.
export QTWEBENGINE_CHROMIUM_FLAGS="--use-gl=angle --use-angle=gl-egl"
