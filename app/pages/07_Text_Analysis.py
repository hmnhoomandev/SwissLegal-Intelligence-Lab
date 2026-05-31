import streamlit as st


def render():
    st.title("Text Analysis")
    st.markdown("### What is this step?")
    st.write("تحلیل تخصصی متن شامل tokenization، TF-IDF و کلمات پرتکرار.")
    st.markdown("### Why does it matter?")
    st.write("در داده‌های حقوقی، متن حاوی بیشترین اطلاعات است و باید به خوبی استخراج شود.")
    st.markdown("### Input")
    st.write("ستون‌های متنی raw_text و cleaned_text.")
    st.markdown("### Output")
    st.write("مجموعه‌ای از ویژگی‌های متنی و insightهای مهم درباره ساختار متن.")
    st.markdown("### Next step")
    st.write("با feature engineering می‌توان متن را برای مدل‌ها آماده کرد.")
