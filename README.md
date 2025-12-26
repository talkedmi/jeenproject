📄 Part 2 – Document Indexing & Embeddings Pipeline
🎯 מטרת החלק

מימוש Pipeline מלא לעיבוד מסמכים טקסטואליים (PDF / DOCX), חלוקתם ל־chunks, יצירת embeddings, ושמירתם במסד נתונים PostgreSQL לצורך שימוש עתידי במערכות חיפוש / RAG.

החלק מדגים תהליך End-to-End:

Document → Text Extraction → Chunking → Embeddings → PostgreSQL

🧱 ארכיטקטורה כללית

קריאת מסמך PDF או DOCX

חילוץ טקסט מלא מהמסמך

חלוקה ל־chunks (Fixed size או לפי פסקאות)

יצירת embedding לכל chunk

שמירת הנתונים במסד PostgreSQL

📂 מבנה תיקיות
project/
│
├── index_documents.py        # סקריפט ראשי
├── README.md                 # קובץ זה
├── .env                      # משתני סביבה
├── data/
│   └── documents/
│       └── sample.pdf        # מסמך לדוגמה
└── venv/                     # סביבה וירטואלית

⚙️ דרישות מערכת

Python 3.10+

PostgreSQL

Virtual Environment (venv)

ספריות עיקריות

pdfplumber

python-docx

psycopg2

python-dotenv

google-generativeai (או mock embeddings)

🔐 משתני סביבה (.env)

יש ליצור קובץ .env בתיקיית הפרויקט:

POSTGRES_URL=postgresql://localhost:5432/document_vectors
GEMINI_API_KEY=your_api_key_here
MOCK_EMBEDDINGS=1


⚠️ הערה:
MOCK_EMBEDDINGS=1 מאפשר הרצה מלאה של הסקריפט גם ללא quota פעיל ב־Gemini API.

🗄️ יצירת טבלת PostgreSQL

לפני הרצת הסקריפט, יש ליצור את הטבלה:

CREATE TABLE IF NOT EXISTS document_vectors (
    id SERIAL PRIMARY KEY,
    chunk_text TEXT,
    embedding FLOAT8[],
    filename TEXT,
    split_strategy TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

▶️ הרצת הסקריפט

לאחר הפעלת הסביבה הווירטואלית:

python index_documents.py


פלט צפוי:

Extracted text length: 12456
Number of chunks: 23
Inserted chunk 1/23
...
Inserted chunk 23/23

🧪 בדיקת הצלחה (אימות במסד הנתונים)
התחברות למסד:
psql document_vectors

בדיקת כמות רשומות:
SELECT COUNT(*) FROM document_vectors;

דוגמה להצגת נתונים:
SELECT id, LEFT(chunk_text, 50), split_strategy
FROM document_vectors
ORDER BY created_at DESC
LIMIT 5;


אם מוחזר מספר גדול מ־0 — התהליך הושלם בהצלחה.

🧠 הערות תכנוניות

השימוש ב־Mock Embeddings נועד לאפשר בדיקה והגשה גם ללא חיבור פעיל ל־API חיצוני

הארכיטקטורה מותאמת להרחבה עתידית (RAG, Vector Search, Agents)

הפרדת שלבים ברורה לצורכי תחזוקה וסקייל

✅ סיכום

חלק זה מדגים מערכת אינדוקס מסמכים מלאה, הכוללת עיבוד טקסט, יצירת embeddings ושמירה במסד נתונים, ומהווה בסיס לשימוש ב־LLM ו־Agents בשלבים מתקדמים יותר של הפרויקט.