"""Tested Python utilities. Standard library only."""
import re

def slugify(text):
    return re.sub(r'[^a-z0-9]+', '-', str(text).lower()).strip('-')

def chunked(items, size):
    if size <= 0:
        raise ValueError('size must be positive')
    return [items[i:i + size] for i in range(0, len(items), size)]

def toy_retrieve(question, docs, k=1):
    q = set(question.lower().split())
    return sorted(docs, key=lambda d: len(q & set(d.lower().split())), reverse=True)[:k]

def overall_band(listening, reading, writing, speaking):
    avg = (listening + reading + writing + speaking) / 4
    return round(avg * 2) / 2
