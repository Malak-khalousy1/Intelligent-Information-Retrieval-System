import ir_datasets

ds = ir_datasets.load("highwire/trec-genomics-2007")

# طباعة استعلامات
for query in ds.queries_iter():
    print(f"{query.query_id}: {query.text}")
    break

# طباعة وثيقة
for doc in ds.docs_iter():
    print(f"{doc.doc_id[:20]}: {doc.text[:500]}")
    break

# Qrels
for rel in ds.qrels_iter():
    print(rel)
    break