# Pinned toolchain and fork setup

Recorded: 2026-12-26.

## Base repository

- Source: `https://github.com/nodexezzz-spec/KirbySuperStarUltraDSPort`
- Base commit: `743f883ae0d210ad66cfc01dd8841c8f4ad6798e` (2026-12-16, "Fix local staging for sharded Kirby overlay banks")
- Local clone: `kirby-ssu-port/` in this workspace.
- GitHub fork: `https://github.com/FlamDNS/KirbySuperStarUltraDSPort` (created 2026-12-26).
- Remotes: `origin` is the fork (`FlamDNS/KirbySuperStarUltraDSPort`), and `upstream` is the source repo (`nodexezzz-spec/KirbySuperStarUltraDSPort`).

## Pinned ndsrecomp

- Repository: `https://github.com/RetroPortingToolKit/ndsrecomp.git`
- Tag: `v0.6.12`
- Commit: `b6873bbc83f65ce3159927405375f7e0b82d0d52`
- Submodule path: `third_party/ndsrecomp`
- Tag check: `git ls-remote https://github.com/RetroPortingToolKit/ndsrecomp.git refs/tags/v0.6.12` returns `b6873bbc83f65ce3159927405375f7e0b82d0d52`.

Nested submodules inside ndsrecomp:

| Path | Commit |
|---|---|
| `external/arm-recomp-core` | `90b6c510a7471c9c7146c0e8c8f5d9e6d7b13e57` |
| `third_party/freebios` | `6d6cfb4953924e4abdaa130aedf71826a055508e` |

## Pinned recomp-ui

- Repository: `https://github.com/RetroPortingToolKit/recomp-ui.git`
- Commit: `c1ec6a01c238203f222f0dc5304571ab8a43d9b5`
- Submodule path: `third_party/recomp-ui`
- This matches the pin in `.github/workflows/android.yml`.

## Verify the pins

```sh
cd kirby-ssu-port
git submodule status
git -C third_party/ndsrecomp rev-parse HEAD
git -C third_party/recomp-ui rev-parse HEAD
git submodule status --recursive
```

Expected top-level output:

```
 b6873bbc83f65ce3159927405375f7e0b82d0d52 third_party/ndsrecomp (b6873bb)
 c1ec6a01c238203f222f0dc5304571ab8a43d9b5 third_party/recomp-ui (c1ec6a0)
```

## Build status

Not built yet. The host compiler build needs CMake 3.20 or newer, Ninja, and a C++20 compiler. The fork's CI job `ndsrecomp-host-toolchain` builds it on Linux with `cmake -S third_party/ndsrecomp/recompiler -B build/ndsrecomp -G Ninja` and runs `ctest`.

On this Windows workspace, Ninja, a host C++20 compiler, and Python 3 are not set up. Use the CI artifact or a Linux/WSL build to get `nds_recompile`. See the ndsrecomp README, "Build from source".
