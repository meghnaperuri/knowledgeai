import sqlite3, re, math
from collections import Counter

def tokens(text):
    return Counter(re.findall(r'\b\w+\b', text.lower()))

def similarity(a,b):
    return sum(v*b[k] for k,v in a.items()) / (math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values())) or 1)

class Store:
    def __init__(self,path):
        self.path=path
        with sqlite3.connect(path) as db:
            db.execute('CREATE TABLE IF NOT EXISTS chunks (id INTEGER PRIMARY KEY, source TEXT, body TEXT)')
    def ingest(self,source,body):
        words=body.split()
        chunks=[' '.join(words[i:i+180]) for i in range(0,len(words),150)]
        with sqlite3.connect(self.path) as db:
            db.execute('DELETE FROM chunks WHERE source=?',(source,))
            db.executemany('INSERT INTO chunks(source,body) VALUES (?,?)',[(source,c) for c in chunks])
        return len(chunks)
    def search(self,query,k=4):
        with sqlite3.connect(self.path) as db:
            rows=db.execute('SELECT id,source,body FROM chunks').fetchall()
        q=tokens(query)
        hits=[dict(id=i,source=s,text=b,score=similarity(q,tokens(b))) for i,s,b in rows]
        return sorted((h for h in hits if h['score']>0),key=lambda h:-h['score'])[:k]
