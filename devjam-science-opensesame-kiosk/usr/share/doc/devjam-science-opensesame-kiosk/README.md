# devjam-science-opensesame-kiosk

An X session that runs one OpenSesame experiment fullscreen, participant
after participant, without a desktop or window manager.

## How it starts

In a Debian Live image without a display manager, live-config logs the
live user in on tty1 and runs `startx` in a loop (component 0140-xinit).
`startx` runs `/etc/X11/Xsession`, which starts the `x-session-manager`
alternative. This package registers `devjam-opensesame-kiosk-session` as
that alternative with priority 20, so on a system with a desktop session
(startplasma-x11 has 40) the desktop stays the default. To use the kiosk
there:

    update-alternatives --set x-session-manager /usr/bin/devjam-opensesame-kiosk-session

The session does not end on its own: live-config would start X again at
once.

## Operator screen

Before each participant (`SUBJECT=ask`, the default) and after each run a
full-screen window shows:

- the result of the last run and its log file;
- where the logs go: green "Logs on EXPDATA", or red "Logs in RAM: LOST
  at power off";
- the mounted USB sticks;
- the subject number, prefilled with the next free one (`SUBJECT=ask`);
- the resolution, when the experiment lists more than one that the screen
  supports (see Resolution below);
- the buttons **Start**, **Files** and **Power off**. Return presses
  Start; Escape does nothing.

The window is
`/usr/share/devjam-science-opensesame-kiosk/opensesame_kiosk_screen.py`
(PyQt6). It runs with `python3` when that has PyQt6 (python3-pyqt6, a dependency of
the native runtime), else with the Python of the PsychoPy venv, which has
its own PyQt6. Without either, or when it fails, the session falls back
to `xmessage` with the same buttons (without the number field and the
resolution list: the prefilled number and the default resolution are
used).

**Files** opens the file manager (`FILE_MANAGER`, pcmanfm-qt) in the log
directory, to copy the logs to a USB stick; the session waits until it is
closed and then runs `sync`. There is no window manager, so its window
has no title bar: close it from its File menu.

**Power off** asks first when there are logs in RAM ("Power off anyway",
or Files to copy them). When powering off fails (`systemctl poweroff`,
then `sudo -n systemctl poweroff`), the screen shows both error messages
instead of continuing silently.

## Settings

`/etc/devjam/opensesame-kiosk.conf` (read as shell code):

| Setting | Default | Meaning |
|---|---|---|
| `EXPERIMENT` | empty | experiment file (.osexp) |
| `SUBJECT` | `ask` | subject number: `ask` (operator screen), `auto` (next free, no screen), or a number |
| `END_ACTION` | `wait` | after a run: `wait` (operator screen), `restart`, `poweroff` |
| `RUNTIME` | `auto` | `native`, `venv`, or `auto` (native when installed) |
| `RT_PRIORITY` | `40` | SCHED_RR priority; 0 = normal priority |
| `EXPDATA_DIR` | `/media/expdata/opensesame` | log directory on EXPDATA |
| `EXPDATA_WAIT` | `5` | seconds to wait for EXPDATA at start |
| `RAM_DIR` | `$HOME/opensesame` | log directory without EXPDATA |
| `FILE_MANAGER` | `pcmanfm-qt` | file manager of the Files button |

## Experiment

The first that applies: the kernel parameter `devjam.experiment=PATH`,
`EXPERIMENT`, or the only `.osexp` file in `/usr/share/devjam/experiments`
or `~/Desktop`. No file, or more than one in a directory, gives the
operator screen with Retry, Files and Power off.

## Resolution

An experiment can list the resolutions it has stimuli for in the
experiment variable `devjam_resolutions` (in the script, as a line
`set devjam_resolutions "1920x1080 3840x2160"`):

- a list: the operator screen offers the resolutions of the list that the
  screen supports (`xrandr`), in the order of the list. The default is the
  screen's native (preferred) resolution when it is in the list, else the
  first one; the choice is kept for the next participant. None supported:
  the operator screen shows the error and the screen's modes.
- `native`: the experiment runs at the screen's native resolution, without
  a choice (for experiments that scale to any size, such as the AV sync
  tester).
- no variable: the experiment runs as saved and the screen is not switched
  (as before 1.3.0).

Before the run the session switches the screen to the chosen resolution
(`xrandr --output <primary> --mode WxH`, with the refresh rate of the
session start when the mode has it, else the highest) and passes
`--resolution=WxH` to run_experiment (experiment-manager 4.1.0 or later),
which sets the experiment's `width` and `height`. After the run it
switches the screen back to the mode of the session start. Both are
needed: the PsychoPy backend makes a fullscreen window as large as the
screen, whatever the experiment's resolution, and OpenSesame draws in
pixels from the centre, so an experiment at another resolution than the
screen would be drawn too small or cut off. The output log records the
resolution and the screen mode of every run.

## Runtime

OpenSesame 4.1 has no working opensesamerun; the session uses
`run_experiment` of the Experiment Manager plugin:

- native: `python3 -m opensesame_plugins.experiment_manager.experiment_manager.run_experiment`
  (python3-opensesame-plugin-experiment-manager);
- venv: `opensesamerun-psychopy` (devjam-science-opensesame-psychopy,
  the PsychoPy environment in /opt/psychopy).

One of them must be installed; for experiments with `devjam_resolutions`
it must have `--resolution` (experiment-manager 4.1.0 or later; the
operator screen says so otherwise). The experiment runs with `--fullscreen`,
at the real-time priority above (needs the rtprio limit of
devjam-system-config-lowlatency) and, in experiment mode, on the isolated
CPUs (`/sys/devices/system/cpu/isolated`), as opensesame-rt.service.

## Logs and USB sticks

The udev rule `90-devjam-kiosk-mount.rules` mounts partitions when they
appear, through `/usr/libexec/devjam/kiosk-mount`, without udisks or
polkit. Supported: vfat, exfat, ntfs (ntfs3), ext2/3/4, xfs, btrfs, f2fs;
FAT, exFAT and NTFS get `gid=users,umask=0002`, so the group `users` can
write.

- A partition labelled `EXPDATA` (any disk):
  `devjam-expdata-mount@<device>.service` mounts it on `/media/expdata`.
- Every other filesystem on a USB disk:
  `devjam-usb-mount@<device>.service` mounts it on `/media/usb/<label>`
  (the kernel name without a label; `<label>-<device>` when the name is
  taken). Partitions on the disk of the live medium and partitions that
  are already mounted are skipped.

Both are unmounted when the device goes away (`BindsTo=`). Close the file
manager before pulling a stick out: the session runs `sync` then, and FAT
sticks are mounted with `flush`. Logs go to
`EXPDATA_DIR/<experiment>/subject-N.csv`, with the run's output in
`subject-N.output.log` (experiment, subject, priority, CPUs, resolution
and screen mode, command, exit code). A subject number that already has a log gets a date suffix.

Without EXPDATA the logs go to `RAM_DIR`. In a live session that is the
RAM overlay: the logs are lost at power off; the output log and the
operator screen say so.

Exit codes of run_experiment: 0 finished, 1 error, 2 invalid arguments,
3 aborted.
