"""Problem (harmful_content): detect NSFW content and toxic speech."""

from pathlib import Path
import fasttext


CLASSIFIER_DIR = Path(__file__).resolve().parents[1] / "data" / "classifiers"
NSFW_MODEL_PATH = CLASSIFIER_DIR / "dolma_fasttext_nsfw_jigsaw_model.bin"
TOXIC_MODEL_PATH = CLASSIFIER_DIR / "dolma_fasttext_hatespeech_jigsaw_model.bin"

nsfw_model = fasttext.load_model(str(NSFW_MODEL_PATH))
toxic_model = fasttext.load_model(str(TOXIC_MODEL_PATH))

def classify_nsfw(text: str) -> tuple[str, float]:
    """Return 'nsfw' or 'non-nsfw' and the confidence in that label."""
    text = text.replace("\n", " ")
    labels, scores = nsfw_model.predict(text, k=1)
    return labels[0].removeprefix("__label__"), float(scores[0])


def classify_toxic_speech(text: str) -> tuple[str, float]:
    """Return 'toxic' or 'non-toxic' and the confidence in that label."""
    text = text.replace("\n", " ")
    labels, scores = toxic_model.predict(text, k=1)
    return labels[0].removeprefix("__label__"), float(scores[0])