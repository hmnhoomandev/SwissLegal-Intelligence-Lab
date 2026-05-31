import streamlit as st


def render():
    st.title("Model Comparison")
    st.markdown("### What is this step?")
    st.write("مقایسه نتایج مدل‌ها از نظر دقت، F1-score و قابلیت توضیح‌پذیری.")
    st.markdown("### Why does it matter?")
    st.write("بهترین مدل همیشه دقیق‌ترین مدل نیست؛ باید سرعت و قابل اعتماد بودن را هم بسنجیم.")
    st.markdown("### Output")
    st.write("جدول مقایسه مدل‌ها و تحلیل trade-off.")
    st.markdown("### Next step")
    st.write("Explainable AI را برای مدل‌های منتخب اجرا می‌کنیم.")
