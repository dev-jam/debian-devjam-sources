# Updating the packages

How to find and build new versions of the source packages in
[`dev-jam/debian`](https://github.com/dev-jam/debian), by hand. The
packages come in a few kinds; each kind has its own way of updating, but
the last part, publishing, is the same for all of them.

## 1. Which packages have a newer version?

```bash
devjam-check-updates
```

(devjam-debian-tools; `-h` for the options.) It reads the checkouts
`~/git/debian-devjam-sources`, `~/git/debian-science-sources` and
`~/git/debian` (`-p`, `-l`, `-r` for other paths) and checks:

* every `debian/watch` of both packaging repositories with `uscan`;
* every other source package in `pool/` that Debian also has (backports
  `~bpo13+N`, Debian packages rebuilt with `+devjamN`) against Debian sid,
  or against trixie (with -updates and -security) when its version is a
  trixie update (`+deb13uN`, kwin).

The output lists NEW versions first, then ERRORs (a watch file that did
not work), then HELD and OLDER ones, and at the end what it cannot check:
the native packages of debian-devjam-sources (they have no upstream), your own
OpenSesame/PsychoPy plugins and xlibre. Exit status 1 means something is
new or failed.

**Holds.** An update that waits on purpose goes into
[`update-holds`](../update-holds), one line per source package:
`<source> <version|*> <reason>`. `*` holds every newer version; a
version holds only that one, so a later release shows up as new again.
The check reports a hold that is no longer needed (the package is up to
date). Remove the line when the reason is gone.

**OLDER** usually means a git snapshot (psychopy follows the dev branch):
uscan sees only the release tags. Look at the branch by hand.

## 2. Version numbers

| Kind | Version | Next build of the same upstream | New upstream |
| --- | --- | --- | --- |
| debian-devjam-sources, native | `X.Y.Z` | Z + 1 (only `debian/` changed) | Y + 1, Z = 0 (installed files changed) |
| debian-devjam-sources, quilt | `<upstream>-N` | N + 1 | `<new upstream>-1` |
| debian-science-sources | `<upstream>-0+devjamN` | N + 1 | `<new upstream>-0+devjam1` |
| backport | `<debian version>~bpo13+N` | `--revision=N` of bpo-build | the new Debian version, `~bpo13+1` |
| Debian package with a local change | `<debian version>+devjamN` | N + 1 | the new Debian version, `+devjam1` |

A published version is never rebuilt with other contents. `check-versions
~/git/debian-devjam-sources ~/git/debian` checks the rule for debian-devjam-sources.

**Old repository name.** Until December 2026 this repository was
`dev-jam/debian-packages` (and debian-science-sources was
`dev-jam/debian-opensesame-psychopy`); GitHub redirects the old names. A
package that has not had a new version since then still names the old
repository in `debian/control` (`Vcs-Git`, `Vcs-Browser`) and
`debian/copyright` (`Source`). Change that with its next version:

```bash
sed -i 's#dev-jam/debian-packages\b#dev-jam/debian-devjam-sources#' DIR/debian/control DIR/debian/copyright
```

## 3. Updating, per kind

### debian-devjam-sources: native packages

The files are in the package directory itself.

1. Change the files; add a changelog entry with the next version
   (`dch -c DIR/debian/changelog -v X.Y.Z`).
2. `build-deb-package DIR` (into `dist/`, with lintian).
3. `check-versions ~/git/debian-devjam-sources ~/git/debian`.
4. Publish (section 4) and commit and push debian-devjam-sources.

### debian-devjam-sources: packages with an upstream project (quilt)

The directory holds only `debian/`; `debian/watch` finds the upstream
tarball (git mode for upstreams without release tags: S, smt-manager,
titta-demo).

1. Add a changelog entry for the new upstream version
   (`dch -c DIR/debian/changelog -v NEW-1 "New upstream release."`).
   For a git-mode package, take the version `uscan --report` prints in
   that directory.
2. `build-deb-package DIR`: it fetches the new tarball with uscan into
   `orig/` and builds from it. If `debian/patches/` exists and a patch
   no longer applies, refresh it (unpack the tarball, copy `debian/`,
   `quilt push -a`, fix, `quilt refresh`) and build again.
3. Check what changed upstream (the upstream changelog or `git log`)
   for new dependencies or files, and test the package.
4. Publish (section 4), commit and push.

### debian-science-sources

One `<source>-debian/` directory per source package; see that
repository's README.

1. `dch -c <source>-debian/changelog -v NEW-0+devjam1 "New upstream release."`
2. The orig tarball: in a copy (`mkdir -p /tmp/u/<source> && cp -a
   <source>-debian /tmp/u/<source>/debian && cd /tmp/u/<source> && uscan
   --download-current-version`), which leaves the tarball next to it.
3. Check the patches against the new version (`quilt push -a` in an
   unpacked tree with `debian/`), the dependencies in `debian/control`
   against upstream's `pyproject.toml`, and `debian/copyright` against
   new files.
4. `scripts/build-src.sh <source> NEW <orig tarball> <source>-debian`;
   results and lintian in `build/<source>/`. Test suites that need other
   local packages: `EXTRA_DEBS="a.deb b.deb"`.
5. Install test: `scripts/chroot-tests/` (or a container).
6. Update the version table in the README, publish (section 4) in the
   component where the old version is, commit and push.

Special cases:

* `ruff`: two orig tarballs and rustc from trixie-backports; follow
  `ruff-debian/README.source` (new `cargo-lock-sdist.patch`, `vendor.sh`,
  `copyright-vendor.py`). `build-src.sh` cannot build it.
* `opensesame-core`: the orig comes from `opensesame-core-debian/get-orig-source`.
* `psychopy`: a snapshot of the dev branch (`<next version>~git<date>.<commit>`).
* `python-fastnumbers`: uscan repacks the tarball (`+ds`, Files-Excluded).
* held packages: see `update-holds`.

### Backports (`~bpo13+N`)

```bash
bpo-build <source>
```

(devjam-debian-tools) fetches the source from unstable (`--testing`,
`--stable` or `--experimental` for another suite) and builds it for trixie
with sbuild; `--from-backports=PKG` and `--allow-unstable=PKG` take build
dependencies from trixie-backports or unstable, `--revision=N` sets the N
of `~bpo13+N`. `bpo-build` without arguments prints the usage. Publish
the result in the component of the old version (mostly `tools`).

### Debian packages with a local change (`+devjamN`)

gprename, kwin, profile-sync-daemon, rtirq, simplescreenrecorder:
`apt source <source>` of the new Debian version, apply the local patch
again, `dch -v <debian version>+devjam1`, build with `sbuild-local`
(`--dist=SUITE` for the target), publish. Keep the patch, not the build
tree. live-build comes from the fork
[`dev-jam/live-build`](https://github.com/dev-jam/live-build); the check
only compares it with sid.

### Not covered by the check

* Your own OpenSesame and PsychoPy plugins: you are upstream; build them
  from their repositories when you release them.
* xlibre: its own build process.
* Wheel repacks: ffpyplayer (`scripts/build-wheels.sh` in
  debian-science-sources), pylink, tittapy, tittalslpy and the eyelink
  packages (whl2deb): look at PyPI by hand.

## 4. Publishing (all kinds)

In `~/git/debian`:

1. Copy the new `.deb` files and the source package (`.dsc`, the
   `.debian.tar.*` or native `.tar.*`, and a new `.orig.tar.*` if any) to
   `pool/<component>/`, with their exact file names.
2. Remove the old version's files from `pool/<component>/`;
   `update-repo.sh` refuses two versions of a package in one component.
3. `scripts/update-repo.sh`: indices, signed Release, commit and push.
4. Check: `grep -c '^Package:' dists/trixie/<component>/source/Sources`
   equals the number of `.dsc` files in `pool/<component>/`; after a few
   minutes the new files are on <https://dev-jam.github.io/debian/>.
