from day15_rag import build_index, collection

n = build_index()
print("indexed", n, "chunks from the kb folder")
print("collection now holds", collection.count(), "chunks")
