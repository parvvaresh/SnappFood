from pathlib import Path

import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.preprocessing.text import tokenizer_from_json

# Must match the sequence length used in ml/models/train_dl_model.py
MAX_LENGTH = 100
SAD_THRESHOLD = 0.5


class SentimentService:
    """Wraps the trained LSTM model and its tokenizer."""

    def __init__(self, model_path: Path, tokenizer_path: Path) -> None:
        self.tokenizer = tokenizer_from_json(tokenizer_path.read_text(encoding="utf-8"))
        # compile=False: the model is only used for inference
        self.model = tf.keras.models.load_model(model_path, compile=False)

    def predict(self, text: str) -> tuple[str, float]:
        sequences = self.tokenizer.texts_to_sequences([text])
        padded = pad_sequences(sequences, maxlen=MAX_LENGTH, padding="post")
        score = float(self.model(padded, training=False)[0][0])
        label = "SAD" if score > SAD_THRESHOLD else "HAPPY"
        return label, score
