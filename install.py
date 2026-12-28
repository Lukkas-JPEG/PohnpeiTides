"""Build and verify a local copy. Never run CK3 or write to its installation."""
from pathlib import Path
import subprocess
import sys


def main():
    if len(sys.argv) != 2:
        sys.exit('Usage: python install.py "path to Crusader Kings III"')
    mod = Path(__file__).resolve().parent
    game = Path(sys.argv[1]).expanduser().resolve()
    if mod.name != "PohnpeiTides" or not (mod / "descriptor.mod").is_file():
        sys.exit("Extract the project into a folder named PohnpeiTides.")
    if game == mod or game in mod.parents or mod in game.parents:
        sys.exit("Keep the mod and CK3 installation in separate folders.")
    settings = game / "launcher/launcher-settings.json"
    if not (game / "game/map_data/definition.csv").is_file() or not settings.is_file():
        sys.exit("Choose the CK3 installation folder containing game and launcher.")
    if "1.21.2" not in settings.read_text(encoding="utf-8-sig"):
        sys.exit("This map build requires CK3 Florin 1.21.2.")
    if sys.flags.optimize:
        sys.exit("Use Python without optimization so verification checks run.")
    for script in ("build_map.py", "verify_map.py"):
        subprocess.run([sys.executable, "-B", mod / "map_integration" / script,
                        game, mod], check=True)
    descriptor = mod.parent / "PohnpeiTides.mod"
    if descriptor.exists():
        print("Preserved existing descriptor. Check that its path points to", mod)
    else:
        contents = (mod / "descriptor.mod").read_text(encoding="utf-8-sig")
        with descriptor.open("x", encoding="utf-8") as out:
            out.write(contents.rstrip() + '\npath="' + mod.as_posix() + '"\n')
    print("Verified mod:", mod)


if __name__ == "__main__":
    main()
