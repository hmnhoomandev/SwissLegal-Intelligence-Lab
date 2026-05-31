# SwissLegal Intelligence Lab

یک پروژه حرفه‌ای Python برای نمایش یک مسیر کامل Data Science و NLP روی تصمیمات دادگاه فدرال سوئیس.

## Project Overview
این پروژه با هدف ساخت یک نمونه‌ی واقعی و حرفه‌ای از کار یک Data Analyst / Data Scientist در حوزه حقوقی طراحی شده است. مسیر شامل:
- Business Understanding
- Data Ingestion با SQLite
- Data Understanding و Data Quality
- Data Cleaning و Exploratory Data Analysis
- Text Analysis و Feature Engineering
- Machine Learning و Deep Learning
- Model Comparison و Explainable AI
- یک داشبورد Streamlit آموزشی و گام‌به‌گام

## Project Structure
- `data/`: داده‌های خام، پردازش‌شده و دیتابیس
- `notebooks/`: دفترچه‌های Jupyter برای هر فصل پروژه
- `src/`: ماژول‌های Python برای بارگذاری، پاکسازی، تحلیل و مدل‌سازی
- `app/`: برنامه Streamlit آموزشی
- `api/`: نقطه آغاز API ساده
- `tests/`: تست‌های واحد پایه
- `reports/`: گزارش‌ها و نمودارهای پروژه
- `models/`: مدل‌ها و فایل‌های ذخیره‌شده

## How to Run
1. نصب وابستگی‌ها:
   ```bash
   pip install -r requirements.txt
   ```
2. ایجاد فایل `.env` از روی `.env.example`
3. اجرای اپلیکیشن Streamlit:
   ```bash
   streamlit run app/streamlit_app.py
   ```

## Skills Demonstrated
- Data Analysis
- Data Science Workflow
- Data Cleaning
- Data Quality Assessment
- SQL Data Ingestion
- Exploratory Data Analysis
- NLP و Text Mining
- Feature Engineering
- Statistical Analysis
- Machine Learning
- Deep Learning
- Model Evaluation
- Explainable AI
- Streamlit App Development
- Python Project Structure
- GitHub Portfolio Readiness

## Notes
- این پروژه با تمرکز بر قابل‌ارائه بودن در GitHub و نمایش گام‌به‌گام مسیر یادگیری طراحی شده است.
- در صورت پیاده‌سازی کامل dataset از Kaggle، باید فایل‌های CSV در مسیر `data/raw/` قرار گیرند.
