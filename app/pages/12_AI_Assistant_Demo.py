import streamlit as st


def render():
    st.title("AI Assistant Demo")
    st.markdown("### What is this step?")
    st.write(
        "یک لایه AI Assistant نمایش می‌دهد که می‌تواند متن حقوقی را خلاصه و نکات کلیدی را استخراج کند."
    )
    st.markdown("### Why does it matter?")
    st.write("این بخش نشان می‌دهد چگونه مدل‌ها می‌توانند برای کاربردهای کمکی در تیم‌های حقوقی استفاده شوند.")
    st.markdown("### Input")
    st.write("متن حقوقی یا تصمیمات دادگاه.")
    st.markdown("### Output")
    st.write("خلاصه، موضوع پرونده و نکات کلیدی قابل فهم برای کاربر نهایی.")
    st.markdown("### How it works")
    st.write("کد این ماژول به گونه‌ای نوشته شده که بعدا با OpenAI یا هر LLM دیگری کار کند.")
    st.info("اگر API key موجود نباشد، پیام مناسب به کاربر نمایش داده می‌شود.")
