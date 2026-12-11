"""Problem (language_identification): identify a document's main language."""

from pathlib import Path

import fasttext


MODEL_PATH = Path(__file__).resolve().parents[1] / "data" / "classifiers" / "lid.176.bin"

model = fasttext.load_model(str(MODEL_PATH))

def identify_language(text: str) -> tuple[str, float]:
    text = text.replace("\n", " ")
    labels, scores = model.predict(text, k=1)
    return labels[0].removeprefix("__label__"), float(scores[0])
