from docling.document_converter import DocumentConverter
import os

converter = DocumentConverter()

all_text = ""

for file in os.listdir("data"):
    if file.endswith(".pdf"):
        result = converter.convert(
            f"data/{file}"
        )

        text = result.document.export_to_markdown()

        all_text += text + "\n"

with open("career_data.txt","w",
          encoding="utf-8") as f:
    f.write(all_text)

print("Extraction Completed")