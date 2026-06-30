from docx import Document

file_path = "data/job_description.docx"

doc = Document(file_path)

print("=" * 60)
print("JOB DESCRIPTION")
print("=" * 60)

for paragraph in doc.paragraphs:
    print(paragraph.text)