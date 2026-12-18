# /// script
# requires-python = ">=3.10"
# dependencies = ["kokoro-onnx", "soundfile"]
# ///
"""Create a private guide from script.json using local Kokoro weights."""
import argparse
import json
import tempfile
from pathlib import Path

import soundfile
from kokoro_onnx import Kokoro


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    parser.add_argument("model", type=Path)
    parser.add_argument("voices", type=Path)
    args = parser.parse_args()
    scenes = json.loads(args.script.read_text(encoding="utf-8"))
    parent = args.script.resolve().parent
    if any("audio" in cue for scene in scenes for cue in scene["cues"]):
        parser.error("Use a script without recording paths. Render recorded cues directly.")
    synth = Kokoro(str(args.model), str(args.voices))
    clips = Path(tempfile.mkdtemp(prefix="guide-", dir=parent))
    for i, scene in enumerate(scenes):
        for j, cue in enumerate(scene["cues"]):
            pcm, rate = synth.create(cue["text"], voice="af_heart", speed=1.055, lang="en-us")
            path = clips / f"{i:02}-{j}.wav"
            soundfile.write(path, pcm, rate)
            cue["audio"] = str(path.relative_to(parent))
    output = parent / (clips.name + ".json")
    output.write_text(json.dumps(scenes, indent=2, ensure_ascii=False), encoding="utf-8")
    print(output.name)


if __name__ == "__main__":
    main()
