from app.core import Store

def test_retrieval(tmp_path):
    s=Store(tmp_path/'test.db')
    s.ingest('aws','Terraform provisions infrastructure')
    s.ingest('food','Apples and oranges')
    assert s.search('Terraform')[0]['source']=='aws'
    assert s.search('unrelated')==[]

def test_replace(tmp_path):
    s=Store(tmp_path/'test.db')
    s.ingest('doc','old text')
    s.ingest('doc','new content')
    assert not s.search('old')
    assert len(s.search('new'))==1
