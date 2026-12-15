# Xenosaga Episode I — Albedo Visual Restoration

Mod and builder by [CursedTolonos](https://github.com/CursedTolonos).

## Download v1.1.0

[![Download Episode-I-Builder.exe](https://img.shields.io/badge/Windows-64--bit-1264A3?style=for-the-badge)](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/download/v1.1.0/Episode-I-Builder.exe) [![Download Episode-I-Builder-Linux-x86_64.tar.gz](https://img.shields.io/badge/Linux-x86__64-23785B?style=for-the-badge)](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/download/v1.1.0/Episode-I-Builder-Linux-x86_64.tar.gz) [![Download Episode-I-Builder-macOS-untested.zip](https://img.shields.io/badge/macOS%2015%2B-Untested-925200?style=for-the-badge)](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/download/v1.1.0/Episode-I-Builder-macOS-untested.zip)

**New in v1.1.0** — An optional **Restored mark**: a small "RESTORED" beside EPISODE I on the title screen, in the same style as EPISODE I, so you can see at a glance that the mod is on. Clear it if another mod changes the title screen, such as a translation. Everything else is the same as v1.0.0, which lets you choose Albedo’s models, Matthews’s cap and the Song of Nephilim movie independently, with untouched US audio or experimental sound edits. English voices and subtitles stay enabled.

If you already use v0.8.1 and like your current setup, keep your pack. The full restoration has the same in-game content. To use another mod for this cutscene, rebuild with **Song of Nephilim movie** unchecked. This leaves both its picture and sound alone.

Tested on Windows with Project Zohar 0.1.5 and Field Minimap. This is a partial restoration of Episode I.

**Mac users:** I don't have a Mac to test this on. If you try it, please [let me know how it went](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/issues) and include your macOS version and chip.

[Setup instructions](#choose-your-builder) · [Release history](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases) · [Report a problem](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/issues)

**No game assets or game images are provided.** This download includes no screenshots, disc images, cutscenes, audio, models, textures or prebuilt mod. The builder uses your own US and Japanese copies of Xenosaga Episode I. Your game data stays on your PC.

I made this for anyone who wants to see the original Japanese version of Albedo’s scenes while keeping the English voices and subtitles.

## Earlier improvements

The English subtitles in the restored shots are steadier, especially when bright objects move behind them. The optional sound edits now preserve stereo separation and leave more of the original music between clicks. You can still turn them off for the untouched US audio.

I tested the Song of Nephilim sequence with Field Minimap enabled on Windows. Playing it through and skipping it both reached the next event. Please let me know if you spot any flicker or hear anything unusual.

Matthews has his original “I AM A BOOZER” cap again. Three shots in the Song of Nephilim sequence now use about 22 more seconds of Japanese footage, including a longer view of the blood on the floor. The scene runs the same length and keeps the English voices and subtitles.

## What it restores

- The original lettering on Matthews's cap.
- Seven Japanese files for Albedo’s character models, skeletons and textures.
- About two minutes of selected Japanese footage in the Song of Nephilim sequence, including the knife shots, original camera angles and MOMO’s reactions.
- An optional sound edit that recreates a brief impact under Albedo’s laughter and restores a few clicks from the Japanese mix. The impact is an approximation.
- An optional "RESTORED" mark beside EPISODE I on the title screen. Nothing else on the title screen changes.

This is a **partial restoration**. Other movies and the later mind-reading shots keep their US presentation.

## What you need

- [Project Zohar](https://github.com/OpokXeno/project-zohar/releases) for your operating system.
- Your **US copy** (SLUS-20469) and the **original Japanese release** (SLPS-29002). For each one, use your own ISO or converted `main.zpk`. Other editions may fail verification.
- A few GB of working space, plus about 10 GB for each ISO you need to convert.

## Choose your builder

All three downloads below build the same v1.1.0 restoration. To change options or upgrade, rebuild the mod and move your old pack outside `mods/x1` before installing the new one.

### Windows 64-bit

Download [Episode-I-Builder.exe](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/download/v1.1.0/Episode-I-Builder.exe) and open it. Python is included.

### Linux x86_64

Download [the Linux builder](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/download/v1.1.0/Episode-I-Builder-Linux-x86_64.tar.gz) and extract it. Open a terminal in the extracted folder and run `./Episode-I-Builder`. If you get a permission error, run `chmod +x Episode-I-Builder` first.

I tested the GUI and built a verified mod on Ubuntu 24.04 under WSL with Project Zohar 0.1.5. You'll need a graphical desktop with X11 or XWayland. Python is included.

### macOS 15 or newer (Apple Silicon and Intel) — untested

**I don't have a Mac to test this on.** If you give it a try, please let me know your macOS version, which chip you have and whether it worked. If it stops, tell me where you got stuck.

1. Install the regular universal [Python 3.14 installer for macOS](https://www.python.org/downloads/macos/) with Tk included.
2. Download [the Mac builder](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/download/v1.1.0/Episode-I-Builder-macOS-untested.zip) and extract the whole ZIP. Keep the files together.
3. Double-click `Start.command`. The first launch needs an internet connection to install the Python packages in your user Library. The builder window will open once setup finishes.

## Build and install

1. Open the builder for your system as described above.
2. Select the Project Zohar folder containing `zconv` and `zmod` (`zconv.exe` and `zmod.exe` on Windows). On Mac, if the tools are inside the app, select the folder containing the app.
3. Select your US game file and your Japanese game file. If the builder found your installed US pack, check the path.
4. Choose a new output file, such as `episode1-restoration.zpk`. Choose any combination of **Albedo models**, **Matthews’s cap** and **Song of Nephilim movie**. If you select the movie, clear **Include experimental sound effects** for untouched US audio. The effects option is disabled without the movie. Clear **Restored mark** to leave the title screen as it is.
5. Click **Build mod**. Once verification finishes, click **Open output folder**.
6. Copy the generated `.zpk` into your Project Zohar user folder under `mods/x1`. Enable **Episode I - Albedo Visual Restoration** in the mod list and start the US game. Keep only one version active.

Disable the mod to go back to the original presentation. If you rebuild, move the previous output first or choose a new filename.

Please share the builder link and keep the generated mod private. If something looks off, let me know which scene you were in, your Project Zohar version and whether you enabled the sound edit. Please leave game files out of bug reports.

[Release notes and SHA-256 checksums](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/tag/v1.1.0)

## Optional source build

On Windows with Python 3.14 installed, extract the source archive and run `Build.cmd` for the command-line version. It installs the pinned NumPy, OpenCV and PyAV packages in a local virtual environment.

To build the standalone GUI yourself, run these commands from the extracted folder in PowerShell.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt pyinstaller==6.22.3
.\.venv\Scripts\python.exe -m PyInstaller --clean Episode-I-Builder.spec
```

The executable is written to `dist`. The builder verifies the files needed for your selection in each game copy against SHA-256 checksums, checks the movie frame count and audio if selected, then runs `zmod check` before saving your mod.

For a command-line build, use `python build.py --help`. Omit individual parts with `--skip-albedo`, `--skip-cap` or `--skip-movie`. Keep at least one part selected. Use `--original-audio` for the unedited US mix with the restored movie and `--no-title-mark` to leave the title screen as it is.

## Follow updates

Select **Watch → Custom → Releases** at the top of this repository to follow this mod. The [Field Minimap for all three episodes](https://github.com/CursedTolonos/project-zohar-field-minimap) has its own release page.
