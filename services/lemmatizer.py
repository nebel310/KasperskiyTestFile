import nltk
from nltk.stem.snowball import RussianStemmer
from functools import lru_cache




nltk.download('punkt', quiet=True)


stemmer = RussianStemmer()



@lru_cache(maxsize=None)
def lemmatize(word: str) -> str:
    """Возвращает основу слова (стемминг)"""
    return stemmer.stem(word)