
import streamlit as st
import requests

API_HOME = "https://fake-news-detection-system-production-bbe5.up.railway.app"
API_URL = "https://fake-news-detection-system-production-bbe5.up.railway.app/predict"

st.set_page_config(page_title="Fake News Detection",page_icon="📰",layout="wide")

def api_status():
    try:
        return requests.get(API_HOME,timeout=2).status_code==200
    except:
        return False

st.sidebar.title("Project Details")
st.sidebar.success("🟢 API Running" if api_status() else "🔴 API Offline")

st.title("📰 Fake News Detection System")
news=st.text_area("Paste News",height=250)

if news:
    a,b=st.columns(2)
    a.metric("Words",len(news.split()))
    b.metric("Characters",len(news))

if st.button("Analyze News"):
    if not news.strip():
        st.warning("Enter news first.")
    else:
        try:
            with st.spinner("Analyzing..."):
                res=requests.post(API_URL,json={"news":news},timeout=15)
            if res.status_code==200:
                pred=res.json()["prediction"]
                if pred=="Real News":
                    st.success("✅ REAL NEWS")
                else:
                    st.error("❌ FAKE NEWS")
                st.subheader("Summary")
                st.write(f"Prediction: {pred}")
                st.write(f"Words: {len(news.split())}")
                st.write(f"Characters: {len(news)}")
                with st.expander("Submitted News"):
                    st.write(news)
            else:
                st.error(res.text)
        except Exception as e:
            st.error(str(e))

st.divider()
st.caption("Developed by Haseeb Ahmad")
