import re
from collections import Counter

STOP = set('a o as os de da do das dos e em um uma para por com que se no na nos nas ao aos é são ou como mais este esta isso ser sua seu suas seus the and of to in is for'.split())

def analyze(text, limit=3):
    if not text.strip():
        raise ValueError('Documento sem texto legível.')
    words = re.findall(r'[^\W\d_]+', text.lower(), re.UNICODE)
    freq = Counter(w for w in words if len(w)>2 and w not in STOP)
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+|\n+', text) if s.strip()]
    def score(s):
        tokens = re.findall(r'[^\W\d_]+', s.lower())
        return sum(freq[w] for w in tokens)/max(len(tokens),1)
    chosen = sorted(sorted(range(len(sentences)), key=lambda i: -score(sentences[i]))[:limit])
    return {'words': len(words), 'characters':len(text), 'keywords':freq.most_common(10), 'summary':'\n'.join(sentences[i] for i in chosen)}

def extract(name, data):
    if len(data)>10*1024*1024: raise ValueError('Limite: 10 MB.')
    if name.lower().endswith('.txt'): return data.decode('utf-8-sig')
    if name.lower().endswith('.pdf'):
        from pypdf import PdfReader
        from io import BytesIO
        return '\n'.join(p.extract_text() or '' for p in PdfReader(BytesIO(data)).pages)
    raise ValueError('Formato não suportado.')
