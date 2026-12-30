# debian-devjam-sources

Monorepo with the package trees for the custom Debian packages.

Each top-level directory is one source package. Every package name starts with `devjam-`, also for packages built from another upstream project, so that no name can clash with a Debian package (packages that follow Debian's own packaging, such as `python3-*`, are in [`dev-jam/debian-science-sources`](https://github.com/dev-jam/debian-science-sources) and keep Debian's names). A native package (most of them) holds the payload files, laid out as they are installed on the target system, plus a `debian/` directory (`control`, `changelog`, `copyright`, `rules`, `install`, `source/format` = `3.0 (native)`, and maintainer scripts or `<package>.maintscript` where needed). Until December 2026 the packages were `dpkg-deb` trees with a `DEBIAN/` directory; their earlier versions are in the git history. Native versions have no Debian revision: `X.Y.Z`, where Z goes up for a change only in `debian/` and Y (or X) for a change of the installed files. They are built with `dpkg-buildpackage`, which also produces a source package (`.dsc` and `.tar.xz`) for `apt source`. Some packages go one step further: their files live in an upstream project, and their directory here holds only `debian/` (source format `3.0 (quilt)`, built from the upstream tarball that `debian/watch` finds): `devjam-conky-system-monitor` ([`dev-jam/conky-system-monitor`](https://github.com/dev-jam/conky-system-monitor)), `devjam-rt-launcher` ([`dev-jam/rt-launcher`](https://github.com/dev-jam/rt-launcher)), `devjam-pipewire-scripts` ([`dev-jam/pipewire-alsa-switch`](https://github.com/dev-jam/pipewire-alsa-switch)), `devjam-tools` ([`dev-jam/devjam-tools`](https://github.com/dev-jam/devjam-tools)), `devjam-thunar-actions` ([`dev-jam/thunar-actions`](https://github.com/dev-jam/thunar-actions)), `devjam-kde-servicemenus` ([`dev-jam/kde-servicemenus`](https://github.com/dev-jam/kde-servicemenus)), `devjam-grub-boot-isos` ([`dev-jam/grub-boot-isos`](https://github.com/dev-jam/grub-boot-isos)), `devjam-plasma-reboot-menu` ([`dev-jam/plasma-reboot-menu`](https://github.com/dev-jam/plasma-reboot-menu)), `devjam-reboot-modes` ([`dev-jam/reboot-modes`](https://github.com/dev-jam/reboot-modes)), `devjam-s-benchmark` ([`Algodev-github/S`](https://github.com/Algodev-github/S)), `devjam-alsa-capabilities` ([`sonida/alsa-capabilities`](https://gitlab.com/sonida/alsa-capabilities)), `devjam-smt-manager` ([`damentz/smt-manager`](https://github.com/damentz/smt-manager)) and `devjam-science-titta-demo` (the staging branch of [`dev-jam/Titta`](https://github.com/dev-jam/Titta)). `build-deb-package` from `devjam-debian-tools` handles all of these kinds of directory; it keeps upstream tarballs in `orig/`.

Built packages are published in the apt repository [`dev-jam/debian`](https://github.com/dev-jam/debian) (served at <https://dev-jam.github.io/debian/>). Installation instructions are in that repository's README.

---

## Packages

The packages in the *Science / lab setups* section are published in the `science` component of the apt repository. All other packages are published in the `main` component.

### Repository & packaging helpers

| Package | Purpose |
| --- | --- |
| `devjam-archive-keyring` | Signing keys for the dev-jam apt repositories (main and external) |
| `devjam-archive-keyring-legacy` | Legacy variant of the keyring package |
| `devjam-external-keyring` | Signing keys for the external apt repositories |
| `devjam-external-keyring-legacy` | Legacy variant of the external keyring package |

### Tools & utilities

| Package | Purpose |
| --- | --- |
| `devjam-tools` | Scripts for audio and video, files and system upkeep, packaged from [devjam-tools](https://github.com/dev-jam/devjam-tools) |
| `devjam-debian-tools` | Debian package builds (`build-deb-package`, `check-versions`, `bpo-build`, `sbuild-local`), update check (`devjam-check-updates`), local apt repositories, live-build helpers |
| `devjam-alsa-capabilities` | Show the audio formats each ALSA output supports, packaged from [alsa-capabilities](https://gitlab.com/sonida/alsa-capabilities) |
| `devjam-smt-manager` | Show the CPU topology and switch logical cores on or off, packaged from [smt-manager](https://github.com/damentz/smt-manager) |
| `devjam-s-benchmark` | S benchmark suite for storage I/O responsiveness, copied to the disk under test with `s-benchmark-copy` |
| `devjam-apt-cleaner` | APT cleanup helper |
| `devjam-fclones-gui-launcher` | Launcher for the fclones GUI |
| `devjam-pipewire-scripts` | Switch between PipeWire and ALSA-only mode |
| `devjam-rt-launcher` | Start applications with real-time priority from a window (`rt-launcher`), as a transient user service like Plasma does, on the isolated CPUs in experiment mode |

### System configuration

| Package | Purpose |
| --- | --- |
| `devjam-system-config` | System-level configuration and systemd tweaks |
| `devjam-system-config-lowlatency` | Low-latency system configuration |
| `devjam-system-config-rtirq` | rtirq configuration with real-time IRQ priorities for audio, USB, parallel port and GPU (diverts `/etc/rtirq.conf`) |
| `devjam-desktop-kernel-hardening` | Kernel hardening settings for desktops |
| `devjam-cpu-powercap` | CPU power cap permission for reading power usage |
| `devjam-reboot-modes` | Warm, cold (with a power cycle) and soft reboots from the start menu or with `reboot-mode`, and a switch for what an ordinary reboot does, packaged from [reboot-modes](https://github.com/dev-jam/reboot-modes) |
| `devjam-sensors-asus-z790-plus-wifi` | Sensor configuration for the ASUS Z790-PLUS WIFI board |
| `devjam-sensors-cautes` | Labels and ignored sensors of `/etc/sensors.d` as sensor names and hidden sensors in the Cautes Flatpak, applied at login |
| `devjam-live-boot-hooks` | Hooks for live-boot systems |
| `devjam-live-config` | Debian Live session settings: no wallet/keyring in the live session, groups of the live user |
| `devjam-conky-system-monitor` | Conky system monitor setup, packaged from [conky-system-monitor](https://github.com/dev-jam/conky-system-monitor) |

### Boot loader

| Package | Purpose |
| --- | --- |
| `devjam-grub-boot-isos` | GRUB menus that boot ISO images from a `boot-isos` directory |
| `devjam-grub-tools` | GRUB menus for Rescuezilla, Clonezilla, Super GRUB2 Disk, hardware info and shutdown/reboot |
| `devjam-grub-theme` | GRUB theme |

### Graphics & display

| Package | Purpose |
| --- | --- |
| `devjam-gpu-mesa-config` | Mesa configuration (VA-API MPEG-4 decoding) |
| `devjam-gpu-intel-config` | Vulkan video on Intel GPUs (Mesa ANV) |
| `devjam-gpu-brave-config` | GPU-related settings for Brave |
| `devjam-gpu-chromium-config` | GPU-related settings for Chromium |
| `devjam-gpu-x11-gtk4-vulkan` | X11 / GTK4 / Vulkan settings |
| `devjam-gpu-x11-synaptics-config` | X11 Synaptics touchpad configuration |
| `devjam-gpu-x11-xlibre-modesetting` | Use the XLibre modesetting driver on Intel and AMD GPUs (TearFree is on by default) |
| `devjam-gpu-x11-xlibre-amdgpu` | Use the amdgpu DDX on AMD GPUs with TearFree (conflicts with `devjam-gpu-x11-xlibre-modesetting`) |
| `devjam-gpu-x11-xlibre-modesetting-atomic` | Atomic mode setting for the modesetting driver |
| `devjam-gpu-x11-xlibre-vrr` | Variable refresh rate for the modesetting or amdgpu driver (not for lab timing) |
| `devjam-gpu-x11-xlibre-asyncflip` | Async flips on secondary outputs for the modesetting or amdgpu driver |
| `devjam-x11-monitor-config` | X11 monitor configurations (e.g. display size) and a script to switch between them |

### Applications & desktop integration

| Package | Purpose |
| --- | --- |
| `devjam-brave-flags-wrapper` | Wrapper that applies persistent flags to Brave |
| `devjam-mpv-config` | mpv configuration |
| `devjam-kde-servicemenus` | KDE (Dolphin) service menus |
| `devjam-plasma-defaults` | System-wide KDE Plasma defaults (Dolphin, lock screen, SDDM theme and X options), the global theme devjam Breeze (panel layout and wallpaper of new users), and per-user Konsole and Dolphin defaults for `devjam-user-defaults` |
| `devjam-plasma-reboot-menu` | Warm, cold and soft reboots (`devjam-reboot-modes`) in the Application Menu, the Application Launcher, the Lock/Logout widget and the logout screen of Plasma 6.3 and 6.4, packaged from [plasma-reboot-menu](https://github.com/dev-jam/plasma-reboot-menu) |
| `devjam-thunar-actions` | Thunar custom actions |
| `devjam-user-defaults` | Per-user defaults (SMPlayer, Conky, and sets of other packages) copied into the home directory, with a "Reset to devjam defaults" command that keeps a backup |
| `devjam-wallpapers` | Desktop wallpapers |

### Science / lab setups

| Package | Purpose |
| --- | --- |
| `devjam-science-tools` | Tools for experimental lab setups |
| `devjam-science-experiment-mode` | Experiment mode: GRUB entries with isolated CPU cores per CPU preset, sound card IRQ pinning, no irqbalance, `switch-rtirq` to run rtirq only in experiment mode (depends on `devjam-system-config-rtirq`); how it works: [`README.md`](devjam-science-experiment-mode/usr/share/doc/devjam-science-experiment-mode/README.md) |
| `devjam-science-opensesame-psychopy` | Settings and launch scripts for OpenSesame and PsychoPy, OpenSesame with real-time priority on the isolated CPUs of experiment mode |
| `devjam-science-opensesame-psychopy-dev` | The same launchers for the PsychoPy dev environment (`install-psychopy-opensesame --dev`), for testing |
| `devjam-science-opensesame-rt` | OpenSesame from the `python3-opensesame` package with real-time priority on the isolated CPUs of experiment mode; in the dev-jam/debian component `experimentation` |
| `devjam-science-tools-matlab` | MATLAB (and Psychtoolbox) launchers and KDE service menus |
| `devjam-science-kde-servicemenus` | KDE service menus for science: packing OpenSesame experiment folders into `.osexp`, EyeLink EDF to ASC |
| `devjam-science-thunar-actions` | Thunar custom actions for science: running MATLAB scripts, EyeLink EDF to ASC |
| `devjam-science-wallpapers` | CLS wallpapers for normal and experiment mode |

---

## Packaging standards

1. **Architecture**
   * Script-only packages (Bash, Perl, Python, config files) use `Architecture: all`.
   * Packages with compiled binaries use the native architecture, e.g. `Architecture: amd64`.

2. **Licensing (DEP-5)**
   * Every package has a [DEP-5](https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/) copyright file, `debian/copyright`, installed at `/usr/share/doc/<package>/copyright` as required by Debian Policy 12.5.
   * It lists upstream sources, per-file copyrights and licenses.
   * Common licenses (GPL, LGPL, Apache-2.0, ...) are referenced via `/usr/share/common-licenses/` instead of quoting the full text.

3. **Build settings**
   * `Rules-Requires-Root: no`: files are owned by `root:root` in the built package without building as root.
   * Maintainer script code for what debhelper handles (the package's own systemd units, tmpfiles, conffile moves and removals) is generated by debhelper, not copied into the scripts.

---

## Building

A native package is built from inside its directory (needs `dpkg-dev` and `debhelper`):

```bash
cd $PACKAGE_NAME && dpkg-buildpackage -us -uc --post-clean
```

The `.dsc`, `.tar.xz`, `.deb`, `.buildinfo` and `.changes` are written to the parent directory. `build-deb-package DIR...` (devjam-debian-tools) builds one or more packages, native or not, into `dist/` and runs lintian.

New upstream and Debian versions: `devjam-check-updates` (devjam-debian-tools) lists them, and [`docs/updating.md`](docs/updating.md) describes how to update each kind of package and publish it.

### Checking a built package

```bash
dpkg-deb --info <package>.deb      # control metadata
dpkg-deb --contents <package>.deb  # payload, including usr/share/doc/<package>/copyright
lintian <package>.deb              # policy checks
```

---

## License

Copyright (C) 2021-2026 Bob Rosbag

Unless stated otherwise in the `copyright` file of a package, the packages in this repository are licensed under the GNU General Public License version 3 or (at your option) any later version (GPL-3.0-or-later). The full license text is in [`LICENSE`](LICENSE).

Some packages also contain files from others under their own license (for example Apache-2.0, GPL-2.0-only or GPL-2.0-or-later). The `copyright` file of each package lists the copyright and license per file.
