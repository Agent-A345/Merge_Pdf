import io
from datetime import datetime

import streamlit as st
from pypdf import PdfReader, PdfWriter


st.set_page_config(page_title="PDF Merger", page_icon="📄", layout="centered")

st.title("📄 PDF Merger")
st.write("Upload multiple PDF files, merge them, and download the final PDF.")

uploaded_files = st.file_uploader(
    "Upload PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    st.subheader("Uploaded Files")
    for i, file in enumerate(uploaded_files, start=1):
        st.write(f"{i}. {file.name}")

    if st.button("Merge PDFs"):
        try:
            writer = PdfWriter()
            total_pages = 0

            for uploaded_file in uploaded_files:
                pdf_bytes = uploaded_file.read()
                reader = PdfReader(io.BytesIO(pdf_bytes))

                for page in reader.pages:
                    writer.add_page(page)
                    total_pages += 1

            merged_pdf = io.BytesIO()
            writer.write(merged_pdf)
            merged_pdf.seek(0)

            filename = f"merged_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

            st.success(f"PDFs merged successfully. Total pages: {total_pages}")

            st.download_button(
                label="Download Merged PDF",
                data=merged_pdf,
                file_name=filename,
                mime="application/pdf"
            )

        except Exception as e:
            st.error(f"Error while merging PDFs: {e}")
else:
    st.info("Please upload at least two PDF files.")