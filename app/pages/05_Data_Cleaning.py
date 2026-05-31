import streamlit as st


def render():
    st.title("Data Cleaning: Before vs After")
    st.markdown("### What is this step?")
    st.write("پاکسازی داده و آماده‌سازی متن برای تحلیل و مدل‌سازی.")
    st.markdown("### Why does it matter?")
    st.write(
        "پاکسازی باعث می‌شود مدل‌ها روی داده قابل اعتمادتر و کم‌نویزتر آموزش ببینند."
    )
    st.markdown("### Input")
    st.write("داده خام و گزارش کیفیت.")
    st.markdown("### Process")
    st.write("حذف ردیف‌های خراب، اصلاح متن و ایجاد raw_text و cleaned_text.")
    st.markdown("### Output")
    st.write("داده تمیز شده و نسخه‌ای برای مدل‌های کلاسیک و Transformer.")
    st.markdown("### Next step")
    st.write("تحلیل اکتشافی و درک بهتر الگوهای پنهان در داده.")
    st.info("این صفحه به‌زودی شکل بصری قبل و بعد به صورت جدول را نمایش خواهد داد.")
