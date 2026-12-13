# Episode I Restoration v0.6.0 Beta 2

[Download the beta builders](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/tag/v0.6.0-beta.2)

**This is a test build.** [v0.5.0 is still the stable release](https://github.com/CursedTolonos/project-zohar-episode-i-restoration/releases/tag/v0.5.0).

## What changed since v0.5.0

- Matthews has his original “I AM A BOOZER” cap again.
- Three shots in the Song of Nephilim sequence now use another 656 frames (about 22 seconds) of Japanese footage in place of the US angles. The running time stays the same.
- This includes the earlier angle on Kirschwasser, a longer dark shot and a longer view of the blood on the floor. The English voices, subtitle wording and optional sound effects from v0.5.0 stay in place.

This is a partial restoration. The English signs and maps are unchanged. I’d especially like to know how the darker shot looks on your screen and whether the subtitles are easy to read. Please include your operating system and Project Zohar version if something goes wrong.

## Build and install

You need Project Zohar and your own US (SLUS-20469) and original Japanese (SLPS-29002) copies of Episode I. Each can be an ISO or a converted main.zpk. Allow about 10 GB per ISO plus several GB of working space. **No game assets, images, screenshots or prebuilt mods are included.**

Download **one** builder from the assets below.

- **Windows x64** — Open Episode-I-Builder.exe.
- **Linux x86_64** — Extract the tar.gz and run ./Episode-I-Builder in the extracted folder. Use a graphical desktop with X11 or XWayland.
- **macOS 15+ (Intel or Apple Silicon), untested** — Install the regular universal Python 3.14 package with Tk from [python.org](https://www.python.org/downloads/macos/). Unzip the Mac archive and double-click Start.command. The first launch needs internet access to install dependencies. I don’t have a Mac, so please let me know if it works for you.

Choose the Project Zohar folder with zconv and zmod, select both game copies and pick a new output filename. Click **Build mod**. Clear the sound effects checkbox if you want untouched US audio.

Close the game. Move your previous restoration pack outside mods/x1, copy the new .zpk into mods/x1 and enable it in the launcher. Keep the old pack for rollback. Please keep generated packs private.
