import streamlit as st
from src.utils import get_dataset_summary


def render():
    st.title("Data Understanding")
    st.markdown("### What is this step?")
    st.write("درک ساختار و محتوای داده، شامل ابعاد، انواع ستون‌ها و نمونه records.")
    st.markdown("### Why does it matter?")
    st.write("اگر داده را نشناسیم، ممکن است در مدل‌سازی یا پاکسازی اشتباه کنیم.")
    st.markdown("### Input")
    st.write("داده خام از SQL یا فایل CSV.")
    st.markdown("### Process")
    st.write("بررسی ابعاد، مقادیر گمشده و انواع داده‌ها.")
    st.markdown("### Output")
    st.write("یک خلاصه اولیه از dataset و ستون‌های مهم.")
    st.markdown("### Next step")
    st.write("بررسی کیفیت داده و یافتن مشکل‌ها قبل از پاکسازی.")
    st.info("این صفحه آماده توسعه است تا داده‌ها از SQLite بارگذاری و خلاصه شوند.")
