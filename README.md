# 📄 PDF Merger

A simple web application built with Python and Streamlit that allows users to upload multiple PDF files, merge them into a single document, and download the merged PDF instantly.

## 🚀 Features

* Upload multiple PDF files
* Automatically merge all pages
* Displays uploaded file names
* Shows total page count after merging
* Download merged PDF instantly
* Simple and lightweight Streamlit interface

## 🛠️ Technologies Used

* **Python**
* **Streamlit** 
* **PyPDF**
* **io module**
* **datetime module**

## 📂 Project Structure
Merge_Pdf/  
├── app.py  
├── requirements.txt  

## ⚙️ Installation

1. Clone the repository

```
git clone https://github.com/Agent-A345/Merge_Pdf.git
```
2. Install the required dependency

```
pip install -r requirements.txt
```
3. **Run the program**

```
streamlit run app.py
```

## 📌 How It Works

1. Users upload multiple PDF files using the Streamlit file uploader.
2. Each uploaded file is read using PdfReader from the pypdf library.
3. All pages from each PDF are added to a PdfWriter object.
4. The merged document is stored in memory using io.BytesIO.
5. A timestamp-based filename is generated.
6. Users can download the merged PDF using the download button.

## 📥 Example Workflow

* Upload multiple PDF files.
* Click Merge PDFs.
* The app processes and merges the files.
* Click Download Merged PDF to save the final document.

## 📸 Future Improvements

* Reorder PDFs before merging
* Remove selected PDFs before processing
* Preview page counts
* Drag-and-drop PDF ordering
