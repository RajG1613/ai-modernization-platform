import streamlit as st
import requests

# 🌍 Replace with your FastAPI Render URL
API_URL = "https://final-test-4-ik91.onrender.com"

st.set_page_config(page_title="AI Modernisation Platform", layout="wide")

st.title("⚡ AI Modernisation Platform")
st.write("Convert, optimize, explain or debug legacy code with AI assistance.")

# User input area
legacy_code = st.text_area("📝 Paste your legacy code here", height=250)

# Target stack dropdown
target_stack = st.selectbox(
    "🎯 Select target stack",
    ["Python", "Java", "Spring Boot", "DotNet"]
)

# Mode selection
mode = st.radio(
    "⚙️ Select operation",
    ["convert", "optimize", "explain", "debug"],
    horizontal=True
)

# Run button
if st.button("🚀 Run"):
    if not legacy_code.strip():
        st.warning("⚠️ Please enter some code before running!")
    else:
        payload = {
            "legacy_code": legacy_code,
            "target_stack": target_stack.lower(),
            "mode": mode
        }
        try:
            with st.spinner("Processing..."):
                response = requests.post(f"{API_URL}/convert", json=payload)
            
            if response.status_code == 200:
                result = response.json()
                st.success("✅ Done!")
                st.subheader("📦 Output")
                st.code(result.get("output", "No output"), language="python")
            else:
                st.error(f"❌ Failed: {response.status_code}")
                st.text(response.text)
        
        except Exception as e:
            st.error("🚨 Error connecting to backend")
            st.text(str(e))
