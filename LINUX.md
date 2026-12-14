# Episode I Restoration Builder for Linux x86_64

Mod and builder by [CursedTolonos](https://github.com/CursedTolonos).

Built on Ubuntu 24.04. Use a graphical desktop with X11 or XWayland. Older distributions may lack the required glibc. No separate Python or Wine installation is needed.

1. Extract the archive and run ./Episode-I-Builder from that folder. If your file manager dropped execute permissions, run chmod +x Episode-I-Builder first.
2. Select the folder with the Linux zconv and zmod executables from https://github.com/OpokXeno/project-zohar/releases.
3. Choose your US game (SLUS-20469) and original Japanese game (SLPS-29002). Each can be an ISO or main.zpk. Allow 10 GB per ISO plus several GB for processing on the output drive.
4. Choose a new .zpk filename and choose the parts you want. Leave the movie unchecked to use a separate cutscene pack. Click Build mod. English voices and subtitles stay enabled. Clear the sound effects checkbox for untouched US audio.
5. Copy the verified pack into mods/x1 in the Project Zohar user folder and enable it in the launcher. Keep only one version active.

For a terminal build use ./Episode-I-Builder --cli --help to see the options.

This builds the same partial restoration as Windows v1.0.0. No game assets or disc images are included. Keep your generated mod private.
Report problems at https://github.com/CursedTolonos/project-zohar-episode-i-restoration/issues
