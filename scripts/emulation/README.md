# Emulator setup snapshot and restore

This folder records the ES-DE, RetroArch and ARMSX2 configuration used on the
uConsole on 2026-10-19, together with its launchers, cover downloader, pack
importer, experimental build helpers and source diff.

Read [the complete setup and limitations](../../docs/emulation-retro.md) before
restoring it. Close the library and emulators, then run from the repository root:

```bash
python3 scripts/emulation/restore.py --dry-run
python3 scripts/emulation/restore.py
```

Restore controls/preferences only with `--only controls`. Use `--target` and
`--applications-dir` for a different destination. Existing changed files are
backed up before replacement. Payload SHA-256 hashes are checked before writing.
Repeated restoration leaves identical files unchanged. Executable bits and the
PS2 ROM directory link are recreated.

`files/` contains text scripts and configurations only. It excludes ROMs, game
archives, BIOS, emulator binaries, commercial assets, cover images, memory cards,
save states and credentials. Scraper account fields are blank in the snapshot.
Emulators and dependencies must be installed separately in the layout described
by the setup guide. The snapshot is intended to reproduce the recorded setup;
it does not automatically install newer emulator releases.

The final requested controller mapping is physical Start/Select, `[` = R,
`]` = L, Escape = menu. Backspace in ES-DE remains unresolved; do not treat the
saved assignment as a confirmed fix. See `validation.json` for the evidence and
limits of the performance, cover and control tests.
