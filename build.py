"""Build locally with the user's own Project Zohar installation."""
import argparse
import sys
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
from render import assemble
import title as title_mark

here = Path(__file__).resolve().parent

def choose(value, label, default=None):
    if not value:
        value = input(label + (f" [{default}]" if default else "") + " > ").strip().strip('"') or default
    if not value:
        raise ValueError("Missing " + label)
    return Path(value).expanduser().resolve()

suffix = ".exe" if os.name == "nt" else ""
toolnames = ("zconv"+suffix, "zmod"+suffix)
tool_label = "Folder containing " + " and ".join(toolnames)

def find_tools(folder):
    dirs = [folder, folder/"bin", folder/"Contents/MacOS", folder/"Contents/Resources"]
    if sys.platform == "darwin":
        dirs.extend(sorted(folder.glob("*.app/Contents/MacOS")))
    for d in dirs:
        pair = tuple(d/name for name in toolnames)
        if all(p.is_file() for p in pair):
            if not all(os.access(p,os.X_OK) for p in pair):
                raise ValueError(f"Check executable permissions on the tools in {d}")
            return pair
    raise ValueError("Choose the " + tool_label.lower())

def environment():
    env = os.environ.copy()
    if getattr(sys,"frozen",False) and sys.platform.startswith("linux"):
        env.pop("LD_LIBRARY_PATH",None)
        if "LD_LIBRARY_PATH_ORIG" in env:
            env["LD_LIBRARY_PATH"] = env["LD_LIBRARY_PATH_ORIG"]
    return env

def build(argv=None, report=lambda message, frame=None: None):
    parser = argparse.ArgumentParser(description=__doc__, epilog="Created by CursedTolonos")
    if argv is None or "--cli" in sys.argv:
        print("Episode I Restoration Builder by CursedTolonos", flush=True)
    for name in ("tools","us","jp","output"):
        parser.add_argument("--"+name)
    parser.add_argument("--original-audio", action="store_true")
    parser.add_argument("--skip-movie", action="store_true", help="Leave the movie and audio untouched")
    parser.add_argument("--skip-albedo", action="store_true", help="Leave Albedo's character files untouched")
    parser.add_argument("--skip-cap", action="store_true", help="Leave Matthews's cap untouched")
    parser.add_argument("--no-title-mark", action="store_true", help="Leave the title screen as it is")
    args = parser.parse_args(argv)
    checks = json.loads((here/"checks.json").read_text())
    def component(key):
        if key.endswith(".pss"):
            return "movie"
        if key.endswith("/matehws.xtx"):
            return "cap"
        if key.startswith("data/char/npc/albelt"):
            return "albedo"
        raise ValueError(f"Unknown restoration file: {key}")
    selected = {key: hashes for key, hashes in checks.items()
                if not getattr(args, "skip_" + component(key))}
    if not selected:
        raise ValueError("Select at least one restoration option.")
    tools = choose(args.tools,tool_label)
    if tools.is_file():
        tools = tools.parent
    conv,mod = find_tools(tools)
    default = Path(os.environ.get("APPDATA","."))/"zohar/data/x1/main.zpk"
    sources = [choose(args.us,"US main.zpk or ISO",default),choose(args.jp,"Japanese ISO or main.zpk")]
    output = Path(args.output).expanduser().resolve() if args.output else here/"Built"/"episode1-restoration.zpk"
    if output.exists():
        raise ValueError(f"{output} already exists. Move it before building again.")
    if output.suffix.lower() != ".zpk":
        raise ValueError("Output must end in .zpk")
    for i, label in enumerate(("US", "Japanese")):
        if sources[i].is_dir():
            sources[i] = sources[i]/"main.zpk"
        if not sources[i].is_file():
            raise ValueError(f"Missing {label} game file: {sources[i]}")
    if sources[0].samefile(sources[1]):
        raise ValueError("Choose two different game copies: US (SLUS-20469) and Japanese (SLPS-29002).")
    output.parent.mkdir(exist_ok=True,parents=True)
    def run(*cmd):
        with tempfile.TemporaryFile() as log:
            proc = subprocess.run(list(map(str,cmd)), stdout=log, stderr=log,
                                  stdin=subprocess.DEVNULL, env=environment(), creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
            if proc.returncode:
                log.seek(max(0,log.tell()-800))
                raise ValueError(f"{cmd[1]} failed. " + log.read().decode("utf8","replace"))
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        root = Path(temp)
        tree = root/"mod"
        tree.mkdir()
        labels = {"albedo": "Albedo character files", "cap": "Matthews cap",
                  "movie": "Song of Nephilim with English voices and subtitles"}
        parts = {component(key) for key in selected}
        description = ", ".join(label for name, label in labels.items() if name in parts)
        if "movie" in parts:
            description += " (original US audio)" if args.original_audio else " (edited effects)"
        if not args.no_title_mark:
            description += ". The title screen shows a Restored mark beside EPISODE I"
        manifest = (here/"mod.toml").read_text(encoding="utf8")
        (tree/"mod.toml").write_text(manifest.replace("@PARTS@", description), encoding="utf8")
        for source in sources:
            if source.suffix.lower() != ".zpk":
                run(conv,"identify",source)
        for idx,(region,source) in enumerate(zip(("us","jp"),sources)):
            report("Checking " + ("US" if idx==0 else "Japanese") + " game files")
            pack = source
            if source.suffix.lower() != ".zpk":
                report("Converting "+region.upper()+" disc. This can take several minutes.")
                run(conv,"convert",source,root/(region+"-data"))
                pack = root/(region+"-data")/"main.zpk"
            if idx == 0:
                base = pack
            for key,hashes in selected.items():
                target = root/"source.bin"
                if key.endswith(".pss"):
                    run(mod,"extract",root/region,"--raw","--game","x1","--pack",pack,key)
                    target = root/region/"files"/key
                else:
                    run(conv,"entry",pack,key.replace("/",chr(92)),target)
                with target.open("rb") as f:
                    digest = hashlib.file_digest(f,"sha256").hexdigest()
                if digest != hashes[idx]:
                    raise ValueError(f"Wrong or unsupported {region.upper()} edition at {key}")
                if idx and not key.endswith(".pss"):
                    dest = tree/"files"/key
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    target.rename(dest)
                else:
                    target.unlink()

        if not args.no_title_mark:
            report("Marking the title screen")
            logo = root/"title.jpg"
            run(conv,"entry",base,title_mark.KEY.replace("/",chr(92)),logo)
            dest = tree/"files"/title_mark.KEY
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(title_mark.marked(logo.read_bytes()))
        if not args.skip_movie:
            report("Preparing English subtitles and audio")
            assemble(root,args.original_audio,report)
        report("Packing and checking the mod")
        result = root/"episode1-restoration.zpk"
        run(mod,"pack",tree,result,"--game","x1")
        run(mod,"check",result,"--game","x1","--pack",base)
        if output.exists():
            raise ValueError(f"{output} appeared during the build. Choose a new filename.")
        result.rename(output)
    print("Ready:",output)
    return output

if __name__ == "__main__":
    try:
        build()
    except (OSError,ValueError,subprocess.CalledProcessError) as error:
        raise SystemExit(f"Build failed: {error}")


