
# 📚 Information Retrieval System - Hybrid Multi-Model Search Engine
* Faculty of Informatics Engineering – Damascus University*

## 🔍 Project Description

This project presents a comprehensive Information Retrieval (IR) system built to support diverse querying environments. By utilizing both traditional and semantic models, the system enables effective search on two contrasting datasets:
- **ANTIQUE**: Non-factoid, long and descriptive queries
- **Lifestyle (LOTTE)**: Short, daily-life factual queries

The system integrates:
- Document preprocessing pipeline
- Multiple representation models (TF-IDF, BM25, BERT, Hybrid)
- Inverted indexing & vector storage (FAISS)
- Query processing and refinement
- Evaluation using MAP, MRR, Precision@10, Recall
- Web-based UI with dynamic interaction, autocomplete, and re-ranking

## ⚙️ Technologies & Tools Used
- **Python**, **FastAPI**, **MongoDB**
- **scikit-learn**, **rank_bm25**, **nltk**, **FAISS**, **joblib**
- **BERT (multi-qa-MiniLM-L6-cos-v1)**, **HappyTransformer**
- **SymSpell**, **WordNet (NLTK)**
- **HTML/CSS/JavaScript** for frontend

## 💡 Key Features
- **Hybrid Retrieval Models**: Combines symbolic (TF-IDF) and semantic (BERT) models to enhance precision.
- **Advanced Query Refinement**:
  - Spelling & grammar correction using SymSpell & T5
  - Query expansion with WordNet synonyms
  - Suggestions from Google/DuckDuckGo
- **Autocomplete & Re-ranking**: Intelligent autocomplete from stored queries + reranking using BERT-based cross-encoders
- **Scalable Search Backend**: Using FAISS and joblib for fast vector search
- **Clustering & Semantic Analysis**: MiniBatchKMeans + SVD for document grouping and query classification
- **Evaluation Suite**: Supports Precision, Recall, MAP, MRR comparisons between models on both datasets

## 🧪 Results Summary

### ANTIQUE Dataset
| Model   | MAP   | MRR   | Precision@10 | Recall  |
|---------|-------|-------|--------------|---------|
| TF-IDF  | 0.700 | 0.803 | 0.576        | 0.576   |
| BM25    | 0.750 | 0.783 | 0.532        | 0.532   |
| BERT    | 0.791 | 0.890 | 0.665        | 0.665   |
| Hybrid  | 0.657 | 0.768 | 0.429        | 0.429   |

### LOTTE Lifestyle
| Model   | MAP   | MRR   | Precision@10 | Recall  |
|---------|-------|-------|--------------|---------|
| TF-IDF  | 0.565 | 0.590 | 0.497        | 0.497   |
| BM25    | 0.750 | 0.783 | 0.532        | 0.532   |
| BERT    | 0.724 | 0.782 | 0.469        | 0.469   |
| Hybrid  | 0.553 | 0.589 | 0.480        | 0.480   |

> **Note**: Query refinement improved precision from 0.665 to 0.725 on ANTIQUE after applying spelling/grammar corrections and expansion.

## 🧠 Skills Acquired
- Advanced Information Retrieval & IR evaluation metrics
- Natural Language Processing: preprocessing, stemming, lemmatization, tokenization
- Deep learning model integration (BERT embeddings, cross-encoders)
- Backend API development (FastAPI)
- Frontend interaction (JS + API fetch)
- Efficient vector-based search (FAISS)
- Model evaluation and experimental analysis


## 📂 Datasets
- [ANTIQUE Dataset](https://ciir.cs.umass.edu/downloads/Antique/)
- [LOTTE Lifestyle](https://huggingface.co/datasets/lotte)

---



## 🧠 مشروع نظام استرجاع معلومات متعدد النماذج
* كلية الهندسة المعلوماتية – جامعة دمشق*

### 📘 وصف المشروع

هذا المشروع يُقدم نظام استرجاع معلومات متكامل يدعم البحث على مجموعتي بيانات مختلفتين كليًا:
- **ANTIQUE**: استعلامات غير مباشرة تتطلب إجابات وصفية.
- **Lifestyle**: استعلامات مباشرة وقصيرة تتعلق بنمط الحياة.

النظام مبني على دمج:
- **معالجة نصوص متقدمة**
- **نماذج تمثيل متنوعة**: TF-IDF، BM25، BERT، وHybrid
- **فهرسة عكسية وتخزين شعاعي باستخدام FAISS**
- **تحسين الاستعلام واقتراحات ذكية**
- **تقييم نماذج باستخدام مؤشرات معيارية**

### 🛠️ الأدوات المستخدمة
- لغة Python وFastAPI وMongoDB
- مكتبات NLP: nltk, rank_bm25, sentence-transformers
- مكتبات تعلم عميق: BERT، T5 (HappyTransformer)
- أدوات الواجهة: HTML، CSS، JavaScript

### ⚙️ أبرز الميزات
- **نموذج هجين Hybrid** يدمج بين التمثيل الرمزي والدلالي
- **تحسين الاستعلام تلقائيًا**: تصحيح إملائي، نحوي، توسيع بالمرادفات
- **اقتراحات فورية** من Google وDuckDuckGo
- **فهرسة مرنة وسريعة** باستخدام FAISS
- **عنقدة المستندات** وتحليل تشابهها
- **واجهة سهلة الاستخدام** تدعم الإكمال التلقائي وترتيب النتائج ديناميكيًا

### 📊 ملخص النتائج

#### مجموعة ANTIQUE
| النموذج | MAP   | MRR   | Precision@10 | Recall  |
|--------|--------|--------|---------------|---------|
| TF-IDF | 0.700 | 0.803 | 0.576         | 0.576   |
| BM25   | 0.750 | 0.783 | 0.532         | 0.532   |
| BERT   | 0.791 | 0.890 | 0.665         | 0.665   |
| Hybrid | 0.657 | 0.768 | 0.429         | 0.429   |

#### مجموعة Lifestyle (LOTTE)
| النموذج | MAP   | MRR   | Precision@10 | Recall  |
|--------|--------|--------|---------------|---------|
| TF-IDF | 0.565 | 0.590 | 0.497         | 0.497   |
| BM25   | 0.750 | 0.783 | 0.532         | 0.532   |
| BERT   | 0.724 | 0.782 | 0.469         | 0.469   |
| Hybrid | 0.553 | 0.589 | 0.480         | 0.480   |

> **ملاحظة**: تحسين الاستعلام رفع الدقة من 0.665 إلى 0.725 بعد التصحيحات والتوسعة.

### 🧠 المهارات المكتسبة
- فهم عميق لمفاهيم ونماذج نظم استرجاع المعلومات
- تطوير خوارزميات المعالجة اللغوية
- دمج نماذج BERT وFAISS وT5
- تصميم واجهات تفاعلية مع خوادم REST
- تحليل وتقييم أداء النماذج باستخدام مؤشرات معيارية


### 📁 روابط قواعد البيانات
- [ANTIQUE Dataset](https://ciir.cs.umass.edu/downloads/Antique/)
- [LOTTE Lifestyle Dataset](https://huggingface.co/datasets/lotte)
