# History of check runs

Every completed full run while building versions 1.1 to 1.11. A "full run" is one execution of `check.bat` (or `python check.py`), which runs the whole test suite and passes only if every test passes; a skipped test counts as a failure. Each run appends a row to `docs/check_history.md`. Your own runs are logged there, and that file stays on your PC. The two 1.11 runs ran the same full suite in groups side by side, with the time estimate test on its own at the end.

For how the tests are organized and how to run them, see [Testing](development/testing.md).

| When | Took | Tests | Passed | Failed | Skipped | Result | Note |
|---|---|---|---|---|---|---|---|
| 2026-11-05 19:57 | 4.2 min | 41 | 3 | 38 | 0 | FAIL | baseline: tests only, app not written |
| 2026-11-05 20:26 | 9.2 min | 41 | 41 | 0 | 0 | PASS | attempt 1: engine, UI, packaging in place |
| 2026-11-05 22:01 | 8.5 min | 50 | 50 | 0 | 0 | PASS | after hand test: dark theme display, whole-cell ticks, remove _H265 |
| 2026-11-05 22:21 | 8.8 min | 55 | 55 | 0 | 0 | PASS | version 1.1: H.265 files listed as skipped |
| 2026-11-05 22:43 | 9.7 min | 55 | 55 | 0 | 0 | PASS | clean copy of the repo, set up from scratch |
| 2026-11-05 22:21 | 8.8 min | 55 | 55 | 0 | 0 | PASS | version 1.1: H.265 files listed as skipped |
| 2026-11-05 23:13 | 13.0 min | 57 | 57 | 0 | 0 | PASS | version 1.2: wording for any H.264 video |
| 2026-11-05 23:27 | 13.7 min | 58 | 58 | 0 | 0 | PASS | version 1.2: player failure reported cleanly |
| 2026-11-06 08:26 | 9.1 min | 91 | 91 | 0 | 0 | PASS | version 1.3: reports, statistics, below-bar conversions, sorting, folders, selection |
| 2026-11-06 08:38 | 9.1 min | 91 | 91 | 0 | 0 | PASS | version 1.3: final build |
| 2026-11-06 13:02 | 27.6 min | 161 | 161 | 0 | 0 | PASS | version 1.4: settings, AV1, downscaling, encoding column, new look |
| 2026-11-06 14:03 | 22.5 min | 163 | 163 | 0 | 0 | PASS | 1.4 fix: several openers of the database no longer clash |
| 2026-11-06 17:48 | 17.3 min | 213 | 213 | 0 | 0 | PASS | version 1.5: full MOV sound, LRV clean-up, new names, session-only compare, player autostart |
| 2026-11-06 20:15 | 32.4 min | 268 | 268 | 0 | 0 | PASS | version 1.6: advanced values, About, detected card, auto start, Start Over |
| 2026-11-07 00:14 | 2.9 min | 268 | 268 | 0 | 0 | FAIL | version 1.6.1: Welcome, tooltips, resizable columns, taskbar icon |
| 2026-11-07 00:27 | 0.0 min | 268 | 268 | 0 | 0 | FAIL | version 1.6.1: rerun after a run stopped early |
| 2026-11-07 00:28 | 25.0 min | 292 | 292 | 0 | 0 | PASS | version 1.6.1: rerun with detailed log |
| 2026-11-07 15:19 | 19.0 min | 341 | 340 | 1 | 0 | FAIL | 1.7: languages, Open file location, Explorer ticking, Settings with About, zoom and drag, clickable progress bar |
| 2026-11-07 16:47 | 18.1 min | 341 | 341 | 0 | 0 | PASS | 1.7: rerun after restarting the PC (process listing was taking 7 s) |
| 2026-11-10 07:08 | 24.7 min | 356 | 356 | 0 | 0 | PASS | 1.7.1: report times and summary, regional CSV, late picture, .MTS, phone durations, VMAF exit code |
| 2026-11-15 21:16 | 22.9 min | 358 | 358 | 0 | 0 | PASS | 1.7.2: frames an edit list hides are not counted |
| 2026-11-15 23:21 | 25.0 min | 375 | 375 | 0 | 0 | PASS | 1.8: DV and Motion JPEG, Skip the test, time estimate from start-up and steady speed |
| 2026-11-16 01:16 | 28.6 min | 382 | 382 | 0 | 0 | PASS | 1.8: 1080i camcorder video, fields counted in pairs, leading frames, check ignores stale results |
| 2026-11-16 22:02 | 23.4 min | 383 | 383 | 0 | 0 | PASS | 1.8.1: side by side shows the conversion, not the original's thumbnail |
| 2026-11-17 17:13 | 3.0 min | 0 | -1 | 1 | 0 | FAIL | 1.8.2: Python crashed in Windows (access violation) before any results; rerun below |
| 2026-11-17 17:16 | 19.5 min | 384 | 384 | 0 | 0 | PASS | 1.8.2: side by side plays the conversion's sound |
| 2026-11-22 12:25 | 24.0 min | 399 | 393 | 6 | 0 | FAIL | 1.9: new translations put in the wrong list; fixed |
| 2026-11-22 12:49 | 23.1 min | 399 | 399 | 0 | 0 | PASS | 1.9: ClipShrink label in every conversion, redo with new settings |
| 2026-11-22 17:47 | 24.1 min | 399 | 399 | 0 | 0 | PASS | 1.9: release run with the version bumped |
| 2026-12-06 15:15 | 19.4 min | 0 | -1 | 1 | 0 | FAIL | 1.9.1: Python crashed in Windows (access violation) before any results |
| 2026-12-06 15:35 | 13.6 min | 0 | -1 | 1 | 0 | FAIL | 1.9.1: Python crashed again (access violation), this time in plain Python code |
| 2026-12-06 15:49 | 0.0 min | 0 | -1 | 1 | 0 | FAIL | 1.9.1: Python crashed at start-up (access violation); the PC needs checking |
| 2026-12-06 18:55 | 0.1 min | 0 | -1 | 1 | 0 | FAIL | 1.9.1: stopped by Windows during the PC restart (code 0x40010004) |
| 2026-12-06 20:20 | 20.6 min | 403 | 403 | 0 | 0 | PASS | 1.9.1: Buy me a coffee in About, Ko-fi badge and FUNDING.yml; after a PC restart |
| 2026-12-07 16:18 | 0.0 min | 1 | 0 | 1 | 0 | FAIL | 1.10: a typing slip in the new appearance test stopped it from loading; fixed |
| 2026-12-07 16:18 | 115.4 min | 0 | -1 | 1 | 0 | FAIL | 1.10: stopped by hand; every new window restyled all earlier ones, so the run slowed to a crawl; fixed |
| 2026-12-07 18:45 | 19.9 min | 413 | 413 | 0 | 0 | PASS | 1.10: Appearance setting (light, dark, same as Windows), step 2 renamed See the savings |
| 2026-12-26 18:24 | 14.3 min | 422 | 421 | 1 | 0 | FAIL | 1.11: new look; the player gave up too early on a busy PC, and the tests crashed on exit after side by side; both fixed |
| 2026-12-26 23:26 | 12.4 min | 423 | 423 | 0 | 0 | PASS | 1.11: new look, player waits for a slow file, clean exit after side by side |
