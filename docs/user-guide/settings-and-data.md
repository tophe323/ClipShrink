# Settings and data

Open **Settings** in the sidebar. The defaults suit most people, so you can leave this page alone. Choices are saved at once and remembered, in `settings.json`. They are locked while a batch is running.

The page has two columns: your settings on the left, and **About ClipShrink** on the right. About shows the version, links to this documentation (with buttons to open it or copy the link), to the project and to your reports folder, a **Buy me a coffee** button that opens the project's Ko-fi page in your browser, the licence, the software ClipShrink is built with, and "What does "no quality loss" mean?".

![The Settings page, with the settings on the left and About ClipShrink on the right](../images/6-settings.png)

## Language

**Language** is the first setting. ClipShrink speaks English, Français, Nederlands, Deutsch, Español, Italiano and Português, each listed by its own name. It starts in English, whatever language Windows uses. A new choice applies at once to every page, with no restart, and is remembered. **Back to the defaults** leaves the language as it is.

The reports you get after that are written in the same language. The translations haven't yet been checked by native speakers. If you spot a wrong or awkward word, please [open an issue](https://github.com/tophe323/ClipShrink/issues).

## Appearance

**Appearance** comes right after Language.

| Choice | What it does |
| --- | --- |
| Same as Windows | The default. ClipShrink is dark when Windows asks apps to be dark (Settings > Personalisation > Colours > Choose your app mode), and light otherwise. If you change it in Windows, ClipShrink follows within a few seconds. |
| Light | Always light. |
| Dark | Always dark: near-black pages, off-white text, and the same colours for the same meanings. |

The change shows at once, with no restart. **Back to the defaults** leaves it as it is.

## Encode with

| Choice | What it does |
| --- | --- |
| Graphics card (fast, recommended) | Uses your NVIDIA card. This is the default, and the entry names the card, for example "NVIDIA GeForce RTX 5080 detected". |
| Processor (slow, works on any PC) | Uses the processor, on any computer. |

ClipShrink checks with a short real encode, for the video format you chose. If the card can't do it, its entry is greyed out, Processor is used, and the page says why:

- **No compatible graphics card:** only NVIDIA is supported so far, so AMD and Intel cards use the processor.
- **A card that can't make this format:** for example, some NVIDIA cards can make H.265 but not AV1. Switching back to H.265 brings the card back.

## Video format

| Choice | What it does |
| --- | --- |
| H.265 (recommended) | The default. It plays on most devices from about 2016 onwards. Files end in `_(h265)`. |
| AV1 | Files are usually smaller, but they play on fewer devices. Files end in `_(av1)`, and a `.mov` original becomes `.mp4`. |

On one real 26-second 1080p clip of 101.4 MB, each of these cleared the quality target:

| Format | Encoded with | Size | Time |
| --- | --- | --- | --- |
| H.265 | Graphics card | 25.9 MB | 81 s |
| H.265 | Processor | 34.2 MB | 152 s |
| AV1 | Graphics card | 23.5 MB | 96 s |
| AV1 | Processor | 17.8 MB | 102 s |

Your results will differ, so check that your TV or phone can play one AV1 file before converting everything.

Whether GoPro's own software accepts AV1 files hasn't been tested.

## Largest size

| Choice | What it does |
| --- | --- |
| Keep the original resolution (recommended) | The default. Nothing is shrunk. |
| 4K, 1080p or 720p | Shrinks anything bigger to fit, keeping its shape. Portrait video is handled too, and videos are never enlarged. |

!!! warning "Shrinking loses detail for good"
    The conversion is compared with a copy of the original shrunk to the same size. So its VMAF score shows how clean the encoding is, not the detail lost by shrinking. These files are labelled **Resized** instead of Verified, and the dialog warns you before you remove their originals.

## Encoding column

Tick this to add an **Encoding** column on the Convert and Compare pages, showing the format, the encoder, the quality setting, the resolution and the bitrate. Conversions made before version 1.4 only show what was recorded then.

Changing any setting except this one clears the current estimate, so run the test encodes again. To change the quality target, see [Advanced settings](advanced-settings.md).

A file that is already converted isn't converted again when you change a setting.

## Welcome screen

**Show the Welcome screen when the app opens** is on by default. Turn it off here or with **Don't show this again** on the screen itself. **Back to the defaults** turns it on again. The screen is skipped when an unfinished batch is waiting.

## Where ClipShrink keeps its data

Everything stays on your PC; nothing is sent anywhere.

| What | Where | Safe to delete? |
| --- | --- | --- |
| Settings | `%LOCALAPPDATA%\ClipShrink\settings.json` | Yes; you get the defaults again. |
| Unfinished batch | `%LOCALAPPDATA%\ClipShrink\state.db` | Only with the app closed (delete any `state.db-*` files next to it too). It only holds the batch you are working on, so ClipShrink can continue after a crash. It is emptied when you exit after a finished batch or click **Start Over**. Your videos are not affected. |
| Working files | `%LOCALAPPDATA%\ClipShrink\work` | Yes, with the app closed. It holds temporary files only. It is emptied after each file and when a conversion batch starts or ends; the test-encode folder is cleared after each estimate. |
| Reports | `%LOCALAPPDATA%\ClipShrink\reports` | Yes. One CSV file per batch, named like `report_2026-11-06_141500.csv`, only for your information. The **About** page has a link to the folder. See [Reports](reports.md). |
| Your conversions | Beside each original, ending in `_(h265)` or `_(av1)`, or `_H265` or `_AV1` before version 1.5 | These are your results. Delete them only if you want to lose them. |

If your account has no `LOCALAPPDATA` folder, ClipShrink uses a `ClipShrink` folder in your home folder instead.

To open the data folder, paste this into the address bar of File Explorer:

```text
%LOCALAPPDATA%\ClipShrink
```

!!! tip
    The **About** column on the Settings page has a link to the reports folder.

## Next steps

- [Advanced settings](advanced-settings.md)
- [Reports](reports.md)
- [FAQ](faq.md)
