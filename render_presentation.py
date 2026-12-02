"""Package Manim scenes and assemble the complete video and review contact sheets."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
SCENES = [
    "Slide01Cover", "Slide02Problem", "Slide03Structures", "Slide04LookupRace",
    "Slide05Benchmarks", "Slide06BreakTests", "Slide07SearchRace", "Slide08SortingRace",
    "Slide08aTimSortWildcard", "Slide08bTimSortRuns", "Slide08cTimSortStability",
    "Slide08dTimSortBenchmarks", "Slide08eLiveDemo", "Slide09Recommendation", "Slide10LearnedQA", "Slide11ThankYouTim",
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--media-dir", type=Path, default=ROOT / "media")
    parser.add_argument("--review", type=Path, help="Export contact sheets for the wildcard slides")
    parser.add_argument("--command", action="store_true", help="Print the command to render all scenes")
    args = parser.parse_args()
    if args.command:
        print("python -m manim --media_dir media presentation.py " + " ".join(SCENES))
        return
    folder = args.media_dir / "videos" / "presentation" / "2160p30"
    missing = [name for name in SCENES if not (folder / f"{name}.mp4").is_file()]
    if missing:
        parser.error("Missing rendered scenes: " + ", ".join(missing))
    (ROOT / "slides").mkdir(exist_ok=True)
    for name in SCENES:
        shutil.copy2(folder / f"{name}.mp4", ROOT / "slides" / f"{name}.mp4")
    with tempfile.TemporaryDirectory(prefix="present-package-") as temp:
        playlist = Path(temp) / "concat.txt"
        # Only repository-owned scene names are used in this ffmpeg manifest.
        playlist.write_text("".join(f"file '{ROOT / 'slides' / (name + '.mp4')}'\n" for name in SCENES))
        subprocess.run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat",
            "-safe", "0", "-i", str(playlist), "-c", "copy", "-movflags", "+faststart",
            str(ROOT / "Group_1_3b1b_Presentation.mp4"),
        ], check=True)
    if args.review:
        args.review.mkdir(parents=True, exist_ok=True)
        for name in SCENES[8:13] + [SCENES[-1]]:
            duration = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(ROOT / "slides" / f"{name}.mp4")], text=True))
            subprocess.run([
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i",
                str(ROOT / "slides" / f"{name}.mp4"), "-vf",
                f"fps={7 / duration},scale=640:-1,tile=4x2:padding=8:margin=8:color=black",
                "-frames:v", "1", str(args.review / f"{name}.png"),
            ], check=True)
    print(f"Packaged all {len(SCENES)} Manim slides and the combined MP4.")


if __name__ == "__main__":
    main()
