import json
import random
import re
from pathlib import Path

from flask import Flask, render_template, request

app = Flask(__name__)

EMOTIONS_PATH = Path(__file__).parent / "static" / "emotions.json"
ICON_PATTERN = re.compile(r"^(?:fas|far|fab|fal|fat|fad) fa-[a-z0-9-]+$")


def load_emotions():
    with EMOTIONS_PATH.open(encoding="utf-8") as source:
        raw_data = json.load(source)

    if not isinstance(raw_data, dict):
        raise ValueError("emotions.json must contain an object with segments.")

    all_emotions = []
    seen_segment_names = set()
    seen_segment_prefixes = set()
    seen_emotions = set()

    for segment_name, segment_emotions in raw_data.items():
        if segment_name in seen_segment_names:
            raise ValueError(f"Duplicate segment name: {segment_name}")
        seen_segment_names.add(segment_name)

        segment_prefix = segment_name.split("(")[0].strip()
        if segment_prefix in seen_segment_prefixes:
            raise ValueError(f"Duplicate segment prefix: {segment_prefix}")
        seen_segment_prefixes.add(segment_prefix)

        if not isinstance(segment_emotions, list):
            raise ValueError(f"Segment '{segment_name}' must contain a list of emotions.")

        for item in segment_emotions:
            if not isinstance(item, dict):
                raise ValueError(f"Invalid emotion entry in segment '{segment_name}'.")

            emotion_name = item.get("emotion")
            icon_name = item.get("icon")

            if not isinstance(emotion_name, str) or not emotion_name.strip():
                raise ValueError(f"Invalid emotion name in segment '{segment_name}'.")
            if emotion_name in seen_emotions:
                raise ValueError(f"Duplicate emotion: {emotion_name}")

            if not isinstance(icon_name, str) or not ICON_PATTERN.match(icon_name):
                raise ValueError(
                    f"Invalid icon class for emotion '{emotion_name}': {icon_name}"
                )

            seen_emotions.add(emotion_name)
            all_emotions.append({"emotion": emotion_name, "icon": icon_name})

    if len(all_emotions) < 2:
        raise ValueError("At least two emotions are required.")

    return all_emotions


ALL_EMOTIONS = load_emotions()


@app.route('/', methods=['GET', 'POST'])
def index():
    selected_emotions = []
    if request.method == 'POST':
        selected_emotions = random.sample(ALL_EMOTIONS, 2)

    return render_template('index.html', selected_emotions=selected_emotions)

if __name__ == '__main__':
    app.run(debug=True)
