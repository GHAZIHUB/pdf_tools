from pathlib import Path
from pypdf import PdfReader, PdfWriter

base_folder = Path(__file__).parent
input_folder = base_folder / "input"
output_folder = base_folder / "output"
split_folder = output_folder / "split_pages"

output_folder.mkdir(exist_ok=True)
split_folder.mkdir(exist_ok=True)

pdf_files = sorted(input_folder.glob("*.pdf"))

if not pdf_files:
    raise FileNotFoundError("No PDF files found in the input folder.")

# Merge all PDFs and collect their text
merged_writer = PdfWriter()
extracted_text = []

for pdf_file in pdf_files:
    reader = PdfReader(pdf_file)
    merged_writer.append(str(pdf_file))

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        extracted_text.append(
            f"--- {pdf_file.name}, page {page_number} ---\n{text}\n"
        )

with (output_folder / "merged.pdf").open("wb") as file:
    merged_writer.write(file)

# Save each page as a separate PDF
for pdf_file in pdf_files:
    reader = PdfReader(pdf_file)

    for page_number, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)

        output_file = split_folder / f"{pdf_file.stem}_page_{page_number}.pdf"
        with output_file.open("wb") as file:
            writer.write(file)

# Save extracted text
(output_folder / "extracted_text.txt").write_text(
    "\n".join(extracted_text),
    encoding="utf-8"
)

print(f"Merged {len(pdf_files)} PDF files.")
print(f"Results saved in: {output_folder}")