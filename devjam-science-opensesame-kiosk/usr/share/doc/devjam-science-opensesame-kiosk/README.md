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

## Settings

`/etc/devjam/opensesame-kiosk.conf` (read as shell code):

| Setting | Default | Meaning |
|---|---|---|
| `EXPERIMENT` | empty | experiment file (.osexp) |
| `SUBJECT` | `auto` | subject number; `auto` counts up from the logs |
| `END_ACTION` | `wait` | after a run: `wait` (message), `restart`, `poweroff` |
| `RUNTIME` | `auto` | `native`, `venv`, or `auto` (native when installed) |
| `RT_PRIORITY` | `40` | SCHED_RR priority; 0 = normal priority |
| `EXPDATA_DIR` | `/media/expdata/opensesame` | log directory on EXPDATA |
| `EXPDATA_WAIT` | `5` | seconds to wait for EXPDATA at start |
| `RAM_DIR` | `$HOME/opensesame` | log directory without EXPDATA |

## Experiment

The first that applies: the kernel parameter `devjam.experiment=PATH`,
`EXPERIMENT`, or the only `.osexp` file in `/usr/share/devjam/experiments`
or `~/Desktop`. No file, or more than one in a directory, gives a message
with "Retry" and "Power off".

## Runtime

OpenSesame 4.1 has no working opensesamerun; the session uses
`run_experiment` of the Experiment Manager plugin:

- native: `python3 -m opensesame_plugins.experiment_manager.experiment_manager.run_experiment`
  (python3-opensesame-plugin-experiment-manager);
- venv: `opensesamerun-psychopy` (devjam-science-opensesame-psychopy,
  the PsychoPy environment in /opt/psychopy).

One of them must be installed. The experiment runs with `--fullscreen`,
at the real-time priority above (needs the rtprio limit of
devjam-system-config-lowlatency) and, in experiment mode, on the isolated
CPUs (`/sys/devices/system/cpu/isolated`), as opensesame-rt.service.

## Logs

A udev rule starts `devjam-expdata-mount@<device>.service` for a partition
labelled `EXPDATA` (vfat, exfat, ntfs3, ext2/3/4, xfs, btrfs or f2fs). It
is mounted on `/media/expdata`, writable for the group `users`, and
unmounted when the device goes away. Logs go to
`EXPDATA_DIR/<experiment>/subject-N.csv`, with the run's output in
`subject-N.output.log` (experiment, subject, priority, CPUs, command,
exit code). A subject number that already has a log gets a date suffix.

Without EXPDATA the logs go to `RAM_DIR`. In a live session that is the
RAM overlay: the logs are lost at power off, and the output log and the
end message say so.

Exit codes of run_experiment: 0 finished, 1 error, 2 invalid arguments,
3 aborted.
