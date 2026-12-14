# Episode I Restoration v0.8.0 Beta 1

[Download the beta builders](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/tag/v0.8.0-beta.1)

**[v0.5.0 is still the stable release](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/tag/v0.5.0).** This beta includes the previous restorations, including Matthews’s cap and the extended Japanese shots in the Song of Nephilim sequence.

## What changed since v0.6.0 Beta 2

- **Steadier English subtitles.** The builder now samples each line across multiple frames so moving highlights are less likely to get mistaken for letters. The timing follows the US copy.
- **Shorter sound edits.** The optional clicks now use seven short edits that preserve the original stereo separation. More of the US music comes through between clicks. The earlier impact effect is still an approximation.
- **English voices and subtitles stay enabled.** Clear the sound effects checkbox for the untouched US mix.

I tested the restored scene in Project Zohar 0.1.3 on Windows with Field Minimap enabled. Playing it through and skipping it both reached the next event without graphics errors. I haven’t tested a full playthrough. If a subtitle flickers or something sounds off, please tell me where it happens and whether the sound effects were on.

## Build and install

You need Project Zohar and your own US (SLUS-20469) and original Japanese (SLPS-29002) copies of Episode I. Each can be an ISO or a converted main.zpk. Allow about 10 GB per ISO plus several GB of working space. **No game assets, images, screenshots or prebuilt mods are included.**

Download **one** builder from the assets below.

- **Windows x64** — Open Episode-I-Builder.exe.
- **Linux x86_64** — Extract the tar.gz and run ./Episode-I-Builder in the extracted folder. Use a graphical desktop with X11 or XWayland.
- **macOS 15+ (Intel or Apple Silicon), untested** — Install the regular universal Python 3.14 package with Tk from [python.org](https://www.python.org/downloads/macos/). Unzip the Mac archive and double-click Start.command. The first launch needs internet access to install dependencies. I don’t have a Mac, so please let me know if it works for you.

Choose the Project Zohar folder with zconv and zmod, select both game copies and pick a new output filename. Click **Build mod**. Clear the sound effects checkbox if you want untouched US audio.

Close the game. Move your previous restoration pack outside mods/x1, copy the new .zpk into mods/x1 and enable it in the launcher. Keep the old pack for rollback. Please keep generated packs private.

