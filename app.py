import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Streamlit Test Uygulaması", page_icon="🚀")

st.title("🚀 Streamlit Cloud Test Sayfası")
st.write("Eğer bu sayfayı görüyorsan, uygulaman başarıyla deploy edilmiş demektir!")

name = st.text_input("Adın nedir?", placeholder="Buraya yaz...")

if name:
    st.success(f"Merhaba {name}! Her şey yolunda çalışıyor. 🎉")

st.subheader("📊 Rastgele Veri Grafiği")
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['A', 'B', 'C']
)
st.line_chart(chart_data)

if st.button("Sürprizi Gör!"):
    st.balloons()
    st.write("Tebrikler! Streamlit Cloud dünyasına hoş geldin.")

st.sidebar.header("Ayarlar")
theme = st.sidebar.selectbox("Bir tema seç", ["Koyu", "Açık", "Renkli"])
st.sidebar.write(f"Seçilen Tema: {theme}")
