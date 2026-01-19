import hashlib

import chromadb.config

def client(path):
    return chromadb.PersistentClient(path=path)

def db_collection(db_path, name):
    db_client = client(db_path)
    return db_client.get_or_create_collection(name=name)

def get_record_id(text):
    return str(hashlib.md5(text.encode('utf-8')).hexdigest())