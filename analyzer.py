import re
from collections import Counter
from math import log1p

STOP = set('a o as os de da do das dos e em um uma uns umas para por com que se no na nos nas ao aos à às é são era eram foi foram ser estar está estão ou como mais menos este esta estes estas esse essa esses essas isso isto aquele aquela sua seu suas seus meu minha nossos nossas não sim nem muito muita muitos muitas também ainda já só sobre entre até quando onde porque qual quais cada pelo pela pelos pelas há tem têm ter pode podem deve devem todo toda todos todas outro outra outros outras the and of to in is for'.split())

def tokens(text):
    return re.findall(r'[^\W\d_]+', text.lower(), re.UNICODE)

def analyze(text, limit=3):
    if not text.strip():
        raise ValueError('Documento sem texto legível.')
    words = tokens(text)
    if not words:
        raise ValueError('Documento sem texto legível.')
    freq = Counter(w for w in words if len(w)>2 and w not in STOP)
    # Preserve paragraph breaks, but join wrapped PDF lines.
    normalized = re.sub(r'(?m)^\s*(?:[A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9][A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9 \t,–-]{8,}|\d+(?:\.\d+)+[ \t]+[^\n.!?]+)\s*$', '', text)
    normalized = re.sub(r'(?<=\w)-\s*\n\s*(?=\w)', '', normalized)
    normalized = re.sub(r'\n[ \t]*\n+', '\n\n', normalized)
    normalized = re.sub(r'(?<!\n)\n(?!\n)', ' ', normalized)
    normalized = re.sub(r'[ \t]+', ' ', normalized)
    candidates = [s.strip() for s in re.split(r'(?<=[.!?])\s+|\n\n+', normalized) if s.strip()]
    def content(s):
        return [w for w in tokens(s) if len(w)>2 and w not in STOP]
    eligible = [(i,s) for i,s in enumerate(candidates) if 8 <= len(tokens(s)) <= 100 and len(content(s)) >= 4 and re.search(r'[.!?]$',s)]
    def score(s):
        terms = content(s)
        return sum(log1p(freq[w]) for w in set(terms))/max(len(terms)**0.7,1)
    selected=[]
    for i,s in sorted(eligible,key=lambda p: -score(p[1])):
        terms=set(content(s))
        if any(len(terms & set(content(t)))/max(len(terms | set(content(t))),1)>0.65 for _,t in selected):
            continue
        selected.append((i,s))
        if len(selected)>=max(1,int(limit)): break
    summary='\n'.join(s for _,s in sorted(selected))
    return {'words':len(words),'characters':len(text),'keywords':freq.most_common(10),'summary':summary}

def extract(name,data):
    if len(data)>10*1024*1024: raise ValueError('Limite: 10 MB.')
    if name.lower().endswith('.txt'): return data.decode('utf-8-sig')
    if name.lower().endswith('.pdf'):
        from pypdf import PdfReader
        from io import BytesIO
        return '\n\n'.join(p.extract_text() or '' for p in PdfReader(BytesIO(data)).pages)
    if name.lower().endswith('.docx'):
        from docx import Document
        from io import BytesIO
        doc = Document(BytesIO(data))
        return '\n\n'.join(p.text for p in doc.paragraphs if p.text.strip())
    raise ValueError('Formato não suportado.')
