import os
from pymongo import MongoClient

def load_queries_to_mongo(file_path: str, collection_name: str):
    """
    تحميل استعلامات من ملف TSV إلى MongoDB
    وتخزينها في تجميعة محددة، مع الاحتفاظ فقط بـ qid و query.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        data = []
        for line in f:
            parts = line.strip().split("\t")
            if len(parts) != 2:
                continue  # تجاهل أي سطر غير صالح
            qid, query = parts
            data.append({
                "qid": int(qid),
                "query": query.strip()
            })

    client = MongoClient("mongodb://localhost:27017/")
    db = client["query_db"]
    collection = db[collection_name]

    collection.delete_many({})
    collection.insert_many(data)

    print(f"✅ تم إدخال {len(data)} استعلام إلى MongoDB في التجميعة '{collection_name}' بنجاح.")

# الاستدعاء من main
if __name__ == "__main__":
    path = r'C:\Users\Lenovo\.ir_datasets\medline\trec-genomics-2004\queries.tsv'
    collection = "queries_medline2" 
    load_queries_to_mongo(path, collection)
