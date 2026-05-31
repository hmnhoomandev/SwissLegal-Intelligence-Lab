import streamlit as st
from src.data_loader import load_raw_dataset, save_to_sqlite
from src.config import DATA_PATH, DATABASE_PATH


def render():
    st.title("Data Ingestion from SQL")
    st.markdown("### What is this step?")
    st.write("بارگذاری داده از فایل و ذخیره آن در SQLite تا شبیه محیط واقعی شرکت عمل شود.")

    st.markdown("### Why does it matter?")
    st.write(
        "در صنایع تجاری، داده معمولا از پایگاه داده‌ها یا data warehouse می‌آید، نه فقط فایل CSV."  
        "این مرحله، ساختن مسیر داده را برای تیم‌های دیگر تضمین می‌کند."
    )

    st.markdown("### Input")
    st.write(f"مسیر داده خام: `{DATA_PATH}`")
    st.markdown("### Process")
    st.write(
        "ابتدا فایل raw خوانده می‌شود، سپس جدول legal_cases در SQLite ساخته می‌شود و داده دوباره با SQL خوانده می‌شود."
    )

    st.markdown("### Output")
    st.write(f"یک فایل دیتابیس SQLite: `{DATABASE_PATH}`")
    st.markdown("### Next step")
    st.write("بعد از دریافت داده، باید آن را درک و بررسی کیفیت آن را انجام دهیم.")

    if st.button("Load raw CSV and save to SQLite"):
        try:
            df = load_raw_dataset(DATA_PATH)
            save_to_sqlite(df)
            st.success("داده با موفقیت به SQLite ذخیره شد.")
            st.write(df.head())
        except Exception as error:
            st.error(str(error))
