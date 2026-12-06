
import re
from collections import Counter


class BasicTokenizer:
    def __init__(self):
        self.special_tokens = ["<PAD>", "<UNK>", "<BOS>", "<EOS>"]

        self.token_to_id = {}
        self.id_to_token = {}

    def train(self, texts):
        """
        Build vocabulary from a collection of text.
        """
        counter = Counter()

        for text in texts:
            tokens = self._split(text)
            counter.update(tokens)

        vocabulary = self.special_tokens + sorted(counter.keys())

        self.token_to_id = {
            token: index
            for index, token in enumerate(vocabulary)
        }

        self.id_to_token = {
            index: token
            for token, index in self.token_to_id.items()
        }

    def _split(self, text):
        """
        Split text into words and punctuation.
        """
        return re.findall(r"\w+|[^\w\s]", text.lower())

    def encode(self, text):
        """
        Convert text into numerical token IDs.
        """
        if not self.token_to_id:
            raise ValueError("Tokenizer has not been trained.")

        tokens = self._split(text)

        return [
            self.token_to_id.get(token, self.token_to_id["<UNK>"])
            for token in tokens
        ]

    def decode(self, token_ids):
        """
        Convert numerical token IDs back into text.
        """
        if not self.id_to_token:
            raise ValueError("Tokenizer has not been trained.")

        tokens = [
            self.id_to_token.get(token_id, "<UNK>")
            for token_id in token_ids
        ]

        return " ".join(tokens)

    @property
    def vocab_size(self):
        return len(self.token_to_id)
