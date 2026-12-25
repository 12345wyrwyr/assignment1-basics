import re
import regex
from cs336_basics.pretokenization_example import find_chunk_boundaries
from multiprocessing import Pool

class Tokenizer:
    def __init__(self, vocab, merges, special_tokens=None):
        self.vocab = vocab
        self.merges = merges
        self.special_tokens = special_tokens if special_tokens is not None else []
    def from_files(cls, vocab_filepath, merges_filepath, special_tokens=None):
        vocab = {}
        with open(vocab_filepath, "r", encoding="utf-8") as f:
            for line in f:
                token, index = line.strip().split()
                vocab[token] = int(index)
                
        merges = []
        with open(merges_filepath, "r", encoding="utf-8") as f:
            for line in f:
                merges.append(tuple(line.strip().split()))

        return cls(vocab, merges, special_tokens)
    def encode(self, text: str) -> list[int]:
        pass
    def encode_iterable(self, iterable: Iterable[str]) -> Iterator[int]:
        pass
    def decode(self, ids: list[int]) -> str:
        pass