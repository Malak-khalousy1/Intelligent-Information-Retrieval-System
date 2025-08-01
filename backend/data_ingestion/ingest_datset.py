# # import sys
# # import os
# # sys.path.append(os.path.abspath(os.path.dirname(__file__) + "/../.."))

# # import ir_datasets
# # from backend.database.connection import get_mongo_connection
# # from backend.logger_config import logger

# # def ingest_dataset(dataset_path: str, batch_size: int = 10000):
# #     try:
# #         logger.info(f"✅ Start loading dataset: '{dataset_path}'")
# #         dataset = ir_datasets.load(dataset_path)

# #         db = get_mongo_connection()
# #         collection_name = dataset_path.replace("/", "_")
# #         collection = db[collection_name]

# #         # ❗احذري: هذا يحذف البيانات القديمة من المجموعة إذا كانت موجودة
# #         # collection.drop()

# #         batch = []
# #         count = 0

# #         for doc in dataset.docs_iter():
# #             doc_dict = {
# #                 "doc_id": doc.doc_id,
# #                 "text": doc.text
# #             }
# #             batch.append(doc_dict)

# #             if len(batch) >= batch_size:
# #                 collection.insert_many(batch)
# #                 count += len(batch)
# #                 logger.info(f"🔄 Inserted {count} documents so far...")
# #                 batch = []

# #         # إدخال ما تبقى من الوثائق
# #         if batch:
# #             collection.insert_many(batch)
# #             count += len(batch)

# #         logger.info(f"✅ Finished ingestion for dataset '{dataset_path}'")
# #         logger.info(f"✅ Total documents ingested: {count}")

# #     except Exception as e:
# #         logger.error(f"🔥 Error during ingestion of '{dataset_path}': {str(e)}")

# # if __name__ == "__main__":
# #     ingest_dataset("antique/train")
# #     # ingest_dataset("lotte/lifestyle/dev/forum")


# import os
# import sys

# # إضافة المسار الجذري للمشروع للمسار العام حتى يعمل الاستيراد
# sys.path.append(os.path.abspath(os.path.dirname(__file__) + "/../.."))

# from backend.database.connection import get_mongo_connection
# from backend.logger_config import logger


# def ingest_docs_with_abstract_only(file_path: str, batch_size: int = 10000):
#     try:
#         logger.info(f"✅ Start ingestion from file: {file_path}")
#         db = get_mongo_connection()
#         collection = db["medline2_docs"]  # اسم المجموعة في MongoDB

#         batch = []
#         count = 0

#         # with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
#         #     for line in f:
#         #         parts = line.strip().split("\t")
#         #         if len(parts) < 3:
#         #             continue
#         #         doc_id = parts[0]
#         #         abstract = parts[2]  # ← هذا هو النص اللي بدنا نخزنه فقط
#         #         batch.append({"doc_id": doc_id, "text": abstract})

#         #         if len(batch) >= batch_size:
#         #             collection.insert_many(batch)
#         #             count += len(batch)
#         #             logger.info(f"🔄 Inserted {count} documents so far...")
#         #             batch = []
#         with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
#             for line in f:
#                 parts = line.strip().split(" ", 1)  # ← split على أول مسافة فقط
#                 if len(parts) < 2:
#                     continue
#                 doc_id = parts[0]
#                 abstract = parts[1]
#                 batch.append({"doc_id": doc_id, "text": abstract})

#                 if len(batch) >= batch_size:
#                     collection.insert_many(batch)
#                     count += len(batch)
#                     logger.info(f"🔄 Inserted {count} documents so far...")
#                     batch = []

#         # إدخال ما تبقى
#         if batch:
#             collection.insert_many(batch)
#             count += len(batch)

#         logger.info(f"✅ Finished ingestion")
#         logger.info(f"✅ Total documents ingested: {count}")
#     except Exception as e:
#         logger.error(f"🔥 Error during ingestion: {str(e)}")


# if __name__ == "__main__":
#     file_path = "C:/Users/Lenovo/.ir_datasets/medline/2004/docs_2.tsv"
#     ingest_docs_with_abstract_only(file_path)
import os
from pymongo import MongoClient
from bson import ObjectId

# إعدادات الاتصال بقاعدة البيانات
client = MongoClient("mongodb://localhost:27017")
db = client["information_retrieval"]
collection = db["medline_trec_pm"]

# المجلد الذي يحتوي الملفات
directory = r"C:\Users\Lenovo\Desktop\New folder (2)"
 # ← عدله حسب مجلدك

# قراءة الملفات وإدخالها
doc_id = 0
batch = []
batch_size = 100  # إدخال على دفعات لتحسين الأداء

for filename in sorted(os.listdir(directory)):
    if filename.endswith(".txt"):
        file_path = os.path.join(directory, filename)

        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read().strip()
            if text:  # تجاهل الملفات الفارغة
                doc = {
                    "_id": ObjectId(),
                    "doc_id": str(doc_id),
                    "text": text
                }
                batch.append(doc)
                doc_id += 1

        # إدخال دفعة عند بلوغ الحجم المحدد
        if len(batch) >= batch_size:
            collection.insert_many(batch)
            print(f"🟢 Inserted {len(batch)} documents...")
            batch = []

# إدخال ما تبقّى بعد آخر دفعة
if batch:
    collection.insert_many(batch)
    print(f"🟢 Inserted last {len(batch)} documents...")

print("✅ تم إدخال جميع الملفات بنجاح إلى MongoDB.")
