// Default layout of a new user's desktop (Look-and-Feel nl.bobrosbag.devjam.desktop).
// Plasma's default panel, sized for the screen by the template, with the
// devjam task manager launchers, and the CLS wallpaper on the desktops.
// Copyright (C) 2026 Bob Rosbag <mail@bobrosbag.nl>
// SPDX-License-Identifier: GPL-3.0-or-later

loadTemplate("org.kde.plasma.desktop.defaultPanel")

var launchers = [
    "preferred://filemanager",
    "preferred://browser",
    "applications:opensesame.desktop",
    "applications:opensesame-rt.desktop",
    "applications:sigmund-analyst-psychopy.desktop",
    "applications:spyder.desktop",
    "applications:org.kde.kate.desktop",
    "applications:tobiiproeyetrackermanager.desktop",
    "applications:org.praat.Praat.desktop",
    "applications:dv.desktop",
    "applications:audacity4-appimage.desktop",
    "applications:org.eduvpn.client.desktop",
    "applications:print-system-information.desktop",
    "applications:org.kde.konsole.desktop",
    "applications:org.kde.discover.desktop",
    "applications:systemsettings.desktop"
]

var allPanels = panels()
for (var i = 0; i < allPanels.length; i++) {
    var tasks = allPanels[i].widgets("org.kde.plasma.icontasks")
    for (var j = 0; j < tasks.length; j++) {
        tasks[j].currentConfigGroup = ["General"]
        tasks[j].writeConfig("launchers", launchers)
    }
}

var desktopsArray = desktopsForActivity(currentActivity())
for (var k = 0; k < desktopsArray.length; k++) {
    desktopsArray[k].wallpaperPlugin = "org.kde.image"
    desktopsArray[k].currentConfigGroup = ["Wallpaper", "org.kde.image", "General"]
    desktopsArray[k].writeConfig("Image", "file:///usr/share/wallpapers/cls/cls_3840.jpg")
}
