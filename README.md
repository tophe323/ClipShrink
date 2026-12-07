# ClipShrink

[![tests](https://github.com/tophe323/ClipShrink/actions/workflows/tests.yml/badge.svg)](https://github.com/tophe323/ClipShrink/actions/workflows/tests.yml)
[![Latest release](https://img.shields.io/github/v/release/tophe323/ClipShrink)](https://github.com/tophe323/ClipShrink/releases/latest)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)
[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/tophe323)

**Shrink your videos to free up disk space, without visible quality loss, and measure every one to be sure.**

ClipShrink is a Windows app that batch converts H.264 videos to H.265, and older DV and Motion JPEG camera videos too. It works on any H.264 video and takes special care of GoPro files, keeping their telemetry. You can also choose AV1, or shrink big videos to 4K, 1080p or 720p, in Settings. Every conversion is compared with its original, frame by frame. Any that miss the quality target get a warning sign, so you decide what to keep. If a result isn't smaller, you keep the original and the app tells you.

![The Compare and clean up page, listing verified conversions with sizes and quality scores](docs/images/4-compare-and-clean-up.png)

*Screenshots show real GoPro footage. The find and compare pages show one real 34-clip batch, redrawn from its saved results. The saving and convert pages show a run on one clip from it, and the settings page shows the defaults. Folder paths are replaced with a neutral one.*

## Download

**[Download ClipShrink-Setup.exe](https://github.com/tophe323/ClipShrink/releases/latest)** (about 160 MB) for Windows 10 or 11, 64-bit.

Run it and it installs. There's no administrator password and nothing else to install.

The installer isn't code-signed yet, so Windows may show "Windows protected your PC". To continue, click **More info**, then **Run anyway**. Each release lists a SHA-256 checksum if you want to check your download first.

## Real results

On one batch of 34 real 1080p GoPro clips, using an NVIDIA graphics card:

| | |
|---|---|
| Before | 10.41 GB |
| After | 4.99 GB |
| Saved | 5.42 GB (52%) |
| Clips that met the target | 34 of 34 |
| Lowest VMAF average | 95.5 (required: 95) |
| Lowest worst-1% score | 90.3 (required: 90) |

Individual clips saved between 9% and 77%. Your results will depend on your footage, so the app measures your own files before you commit.

## How to use it

The app opens on a Welcome screen that says what it does, with a **Choose folder** button to get started.

![Welcome screen](docs/images/0-welcome.png)

### 1. Find your videos
Pick a folder. ClipShrink looks through it and every folder inside it, and lists every H.264, DV and Motion JPEG video. Videos that are already H.265 are shown as skipped. To convert straight away without the test encodes, click **Skip the test, convert now**.

![Find videos page](docs/images/1-find-videos.png)

### 2. See the savings
Before anything converts, the app makes short test encodes from your own files and shows the expected saving and time.

![See the savings page](docs/images/2-see-the-saving.png)

### 3. Convert
Each conversion is saved beside its original with `_(h265)` added to the name, or `_(av1)` for AV1. A shrunk one also gets its size, for example `_(1080p)_(h265)`. You can pause at any time. If your PC crashes, reopen the app and it continues, skipping finished files.

![Convert page](docs/images/3-convert.png)

### 4. Compare and clean up
Play any original beside its conversion, in sync, with frame stepping and 100%, 200% and 400% zoom that you can drag around. It starts by itself, and the space bar pauses it. Left is the original and right is the conversion. The list shows the videos from this session.

![Side by side playback of a snowy mountain view, identical on both sides](docs/images/side-by-side.jpg)

Click any column title to sort, and drag its edge to resize. Hover over the VMAF columns for a short explanation. Right-click a row to open its folder. **Select All** and **Select Recommended** tick files for you, and Recommended leaves out anything with a warning sign. Ctrl+click, Shift+click and Ctrl+A tick rows the way you'd select files in Explorer. When you're happy, you can send originals to the Recycle Bin, then remove the added tags from the new names. Both steps are optional, ask you to confirm and show a progress bar.

### Settings
**Language** comes first: English, Français, Nederlands, Deutsch, Español, Italiano or Português, switched at once. The translations haven't yet been checked by native speakers, so corrections are welcome. The rest of the defaults suit most people. If you want, you can choose the graphics card or the processor, H.265 or AV1, and a largest size. Shrinking loses detail for good, so those conversions are labelled Resized, and they're checked against a shrunken copy of the original. You can also show an Encoding column with the format, quality setting, resolution and bitrate.

An Advanced section, locked until you confirm you understand it, lets you set your own VMAF values. See [Advanced settings](https://tophe323.github.io/ClipShrink/user-guide/advanced-settings/).

![Settings page](docs/images/6-settings.png)

### Start Over
Each batch leaves a CSV report in a folder you can open from **About**, which sits beside the settings. When you're finished, exit or click **Start Over**. ClipShrink then forgets those files, so changes you make outside the app can't confuse it. If you scan the folder again, an original with a conversion beside it isn't ticked.

## What "no quality loss" means here

Truly lossless H.265, where every pixel stays identical, usually makes files **larger** than the originals. So ClipShrink uses a measured definition instead.

It scores every frame with [VMAF](https://github.com/Netflix/vmaf), Netflix's open measure of how video looks to people, from 0 to 100. A conversion is **recommended** only if:

- the **average** score is at least **95**
- the **worst 1% of frames** score at least **90**

If a file misses that target even at the best setting, ClipShrink still converts it and marks it with a ⚠ warning sign. There's no lower limit by default, so check those files yourself. Removing their originals needs an extra confirmation.

That's a measurement, not a mathematical guarantee. Use the side by side player if you want to judge a clip with your own eyes.

## What it keeps

- **Sound, GoPro telemetry, timecode and camera info, where present:** copied byte for byte, and checked afterwards.
- **Resolution, frame count, frame rate and duration:** checked against the original.
- **Capture dates:** both the date inside the file and the file's created and modified dates.
- **Your originals:** only read during conversion. Deleting is a separate step, re-checks each conversion first, and goes to the Recycle Bin.

## Limitations

- **Windows only**, with one file converted at a time.
- **File types:** full conversions have been tested on MP4 files. MOV, MKV and others are found by the scan, but conversions of them haven't been tested yet.
- **Real-world testing so far:** one person's GoPro footage, plus generated test clips.
- **Speed:** NVIDIA graphics cards are used by default and are much faster. Other PCs use the processor.
- **AV1:** it plays on fewer devices, and whether GoPro's own software accepts it hasn't been tested. On one real clip it made a file of 23.5 MB with the graphics card and 17.8 MB with the processor, against 25.9 MB for H.265. It has only been tested on that clip and on generated clips.
- **Telemetry:** tested on generated tracks in GoPro's format and on a HERO3-era clip, which has no telemetry track. It hasn't yet been tested on a real HERO5-or-later file with GPS data. Check a clip in your own telemetry tool before deleting its original.
- **Google Drive for desktop:** the Recycle Bin hasn't been tested on a Drive-mounted `G:` drive. Try one small file first, and cancel if Windows warns about permanent deletion.
- **Shrinking:** tested on generated clips only, including 5.3K, 4K, portrait and rotated video. It hasn't been tested on real footage yet.
- **Very large files:** nothing over 4 GB has been tested yet, and 4K has only been tested on short clips.
- **Compatibility:** H.265 plays on most devices from about 2016 onwards, but some older ones can't play it.

Reports on any of these are very welcome.

## How it works

ClipShrink is a Python app that runs FFmpeg to encode and measure, mpv to play, and Qt to draw the window. FFmpeg can't write GoPro's data tracks into an MP4, so ClipShrink builds the final file itself: everything from the original, with only the video swapped.

Read the full explanation in **[How it works](docs/how-it-works.md)**.

## For developers

```bat
setup_dev.bat
check.bat
```

`check.bat` runs the full test suite, about 10 minutes, and needs a real GoPro clip in `tests/real_clip/`. Tests prove the quality target on every conversion, using their own measurement code rather than the app's. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [history of check runs](docs/test-history.md).

## Licence

[GPL-3.0](LICENSE). The installer bundles FFmpeg, x265, VMAF, mpv and Qt, listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

ClipShrink is an independent project, not affiliated with GoPro, Google, NVIDIA or Netflix. It comes with no warranty, so keep a backup of footage you can't replace.

Built with [Claude Code](https://claude.com/claude-code).
