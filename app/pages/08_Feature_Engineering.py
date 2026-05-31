import streamlit as st


def render():
    st.title("Feature Engineering")
    st.markdown("### What is this step?")
    st.write("ساخت ویژگی‌های عددی و برداری از داده متنی و متاداده.")
    st.markdown("### Why does it matter?")
    st.write("مدل‌ها تنها روی ویژگی‌های عددی کار می‌کنند؛ Feature Engineering پل بین داده و مدل است.")
    st.markdown("### Input")
    st.write("داده تمیز شده و تحلیل شده.")
    st.markdown("### Output")
    st.write("ویژگی‌هایی مثل Bag-of-Words، TF-IDF و embeddings.")
    st.markdown("### Next step")
    st.write("مدل‌های سنتی و پیشرفته را روی این ویژگی‌ها آموزش می‌دهیم.")
