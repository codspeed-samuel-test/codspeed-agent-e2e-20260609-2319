import pytest

from textmetrics import levenshtein, ngram_counts, word_frequencies

LONG_TEXT = " ".join(["the quick brown fox jumps over the lazy dog"] * 50)
LONG_STR_A = "kitten" * 50
LONG_STR_B = "sitting" * 50


def test_bench_word_frequencies(benchmark):
    result = benchmark(word_frequencies, LONG_TEXT)
    assert len(result) > 0


def test_bench_levenshtein(benchmark):
    result = benchmark(levenshtein, LONG_STR_A, LONG_STR_B)
    assert result > 0


def test_bench_ngram_counts(benchmark):
    result = benchmark(ngram_counts, LONG_TEXT)
    assert len(result) > 0


def test_bench_ngram_counts_trigrams(benchmark):
    result = benchmark(ngram_counts, LONG_TEXT, 3)
    assert len(result) > 0
