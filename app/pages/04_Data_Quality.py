import streamlit as st


def render():
    st.title("Data Quality Check")
    st.markdown("### What is this step?")
    st.write("بررسی مسائل کیفیت داده از جمله missing values، duplicates و متن‌های خراب.")
    st.markdown("### Why does it matter?")
    st.write(
        "کیفیت ضعیف داده می‌تواند مدل‌ها را گمراه کند و نتایج نادرست تولید کند."
    )
    st.markdown("### Input")
    st.write("داده‌ای که قبلا درک شده و آماده پاکسازی است.")
    st.markdown("### Process")
    st.write("شناسایی و گزارش موارد مشکل‌دار برای تصمیم‌گیری در مرحله cleaning.")
    st.markdown("### Output")
    st.write("یک گزارش کیفیت داده و فهرست مشکلات داده.")
    st.markdown("### Next step")
    st.write("پاکسازی و اصلاح داده‌ها بر اساس گزارش کیفیت.")
