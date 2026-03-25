import streamlit as st
import PyPDF2

st.title("📄 Legal Contract Risk Analyzer")

def extract_text_from_pdf(uploaded_file):
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    text = ""

    for page in pdf_reader.pages:
        text += page.extract_text() or ""

    return text

def analyze_contract(text):
    text = text.lower()

    if "terminate" in text:
        return "⚠️ HIGH RISK"
    elif "agreement" in text:
        return "⚠️ MEDIUM RISK"
    else:
        return "✅ SAFE"

uploaded_file = st.file_uploader("Upload Contract PDF", type=["pdf"])

if uploaded_file is not None:
    text = extract_text_from_pdf(uploaded_file)

    if text.strip():
        st.write("### 📄 Extracted Text Preview")
        st.write(text[:500])

        result = analyze_contract(text)

        st.subheader("📊 Analysis Result")
        st.success(result)
    else:
        st.error("Could not extract text from PDF")