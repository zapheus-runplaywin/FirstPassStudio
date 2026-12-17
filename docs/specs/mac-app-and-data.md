# The Mac app and its data

**Rule prefix:** APP

## Intent

Studio is a Mac app that a club volunteer installs and opens on stream night. It must start cleanly, never lose the
night's settings (a crash, a full disk, a half-written file, an update, a second Mac), be easy to move between Macs, and
be hardened enough that a stranger's file or library can't run as Studio. Studio runs only while someone has it open.

## Rules

### APP-1 The app starts off air, and Studio runs only while a window is open
The app starts in the menu bar, off air; Open Studio puts it on air with the Output page. A helper that crashes
mid-stream is started again by itself with the score and clock it had. Closing the last Studio window asks first:
Cancel stays on air, Take Off Air stops Studio.
- Decided: 19 October 2026 (#63); off air at start, 21 October 2026 (#131); tested, 27 October 2026 (#322)
- Code: `desktop/main.ts`, `desktop/windows.ts`
- Tests: `test/app.test.mts::the app starts off air in the menu bar, and Open Studio puts it on air with the Output page`, `test/app.test.mts::closing the last Studio window asks first: Cancel stays on air, Take Off Air stops Studio`
- Guide: [On air and off air](../user-guide/index.html#s2-2)

### APP-2 A port already in use is said in one sentence
Starting on a port something else holds, Studio says so in one plain sentence and exits with code 3, which the app
recognises, instead of a stack trace and five restarts.
- Decided: architecture review decision D4, 24 October 2026 (#213)
- Code: `server.ts`
- Tests: `test/port-in-use.test.mts`
- Guide: [When something isn't right](../user-guide/index.html#s10-7)

### APP-3 Settings live in a data folder, brought up to date after an update
Studio keeps its settings in a data folder, not inside the app. After an update each migration step runs from an old
folder, with a backup made first; a folder saved by a newer Studio is left alone. On a new computer the pages are served
and the API explains what's missing instead of failing.
- Decided: 15 October 2026 (#46)
- Code: `datadir.ts`, `migrations.ts`
- Tests: `test/migrations.test.mts`, `test/basics.test.mts`
- Guide: [The data folder](../user-guide/index.html#s10-2)

### APP-4 A save is never half written
Every settings file is saved in one step that replaces the old file, leaving no temporary file; a failed save leaves the
old file as it was; saves close together land newest last; and a file that is there but broken is moved aside and
reported rather than silently read as empty.
- Decided: architecture review decision D2, 24 October 2026 (#212)
- Code: `savefile.ts`
- Tests: `test/savefile.test.mts::a save that fails leaves the old file untouched and no temporary file`, `test/savefile.test.mts::readJson moves a broken file aside, reports it, and gives the fallback`, `test/savefile.test.mts`

### APP-5 Settings can live in iCloud Drive, one folder per Mac, with some files kept on the Mac
Settings can move into iCloud Drive and back safely, with a subfolder per Mac and a second Mac of the same name spotted.
Some files stay on the Mac wherever the settings are (the debug log, keys and tokens, FirstPass stats, recordings and
the rest of `LOCAL_ONLY`), and every file Studio saves is either one that moves or one that stays.
- Decided: 21 October 2026 (#141, #147)
- Code: `datalocation.ts::const LOCAL_ONLY`
- Tests: `test/datalocation.test.mts::every file Studio saves is either a setting that moves or one that stays on the Mac`, `test/datalocation.test.mts`
- Guide: [Settings in iCloud Drive](../user-guide/index.html#s10-3)

### APP-6 Back up and restore every setting, without another Mac's own
Back up… saves every setting as a zip named with the date and time, without the files that stay on the Mac. Restore
backs this Mac's settings up first, keeps this Mac's media when the backup has none, keeps this Mac's own lock, ffmpeg
and PlayHQ address, never brings another Mac's own files, and never writes outside the settings folder.
- Decided: 24 October 2026 (#205, #206, #208); this Mac's own, 27 October 2026 (#321)
- Code: `datalocation.ts`, `zip.ts`
- Tests: `test/settings-export.test.mts`, `test/settings-restore.test.mts`
- Guide: [Backup and restore](../user-guide/index.html#s10-4)

### APP-7 Updates install the newest version in one restart, and What's new shows once
Downloads aren't handed over as they arrive, so a newer update can replace one already downloaded and install in one
restart; Restart to update asks first, and quitting installs the newest download. What's new shows once, the first time
the app opens after an update, listing every change since the version last opened.
- Decided: 20 October 2026 (#109); asking first, 26 October 2026 (#288); What's new, 24 October 2026 (#210, #233), once, 27 October 2026 (#324)
- Code: `desktop/updates.ts`, `desktop/whatsnew.ts`
- Tests: `test/updates.test.mts`, `test/whatsnew.test.mts::shows once: the same version again shows nothing`, `test/whatsnew.test.mts`
- Guide: [Updates](../user-guide/index.html#s10-5)

### APP-8 The app is hardened: one signed archive, the least entitlements, only a signed NDI runtime
The code is one signed archive (asar) with the fuses that stop the app running as plain Node, the entitlements are the
least it needs, and what must run from disk points at the copy unpacked beside the archive. The app packs only the files
`package.json` lists, so every module it loads must be listed. It is built for Apple silicon only. Only an NDI runtime
whose signature verifies with Vizrt's or NewTek's Developer ID is loaded.
The app's update check uses a semver clear of known advisories, and the native modules build with a patched tar.
- Decided: security review S4 and S7, 24 October 2026 (#244, #245); Apple silicon, 16 October 2026 (#50); patched semver and tar, Dependabot triage asked by Matt, 17 December 2026
- Code: `package.json`, `build/entitlements.mac.plist`, `unpacked.ts`, `desktop/signed.ts`
- Tests: `test/app-hardening.test.mts`, `test/packaging.test.mts`, `test/ndi-signed.test.mts`
- Guide: [The Mac app](../user-guide/index.html#sr-1)
