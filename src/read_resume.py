
from pathlib import Path
import fitz  # PyMuPDF

# Find the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Define the input and output files
RESUME_PATH = PROJECT_DIR / "resume" / "resume.pdf"
OUTPUT_PATH = PROJECT_DIR / "output" / "resume_text.txt"


def extract_resume_text():

    # Check whether the resume exists
    if not RESUME_PATH.exists():
        print("ERROR: Resume PDF not found!")
        return

    # Open the PDF document
    document = fitz.open(RESUME_PATH)

    extracted_text = ""

    # Read each page
    for page_number, page in enumerate(document, start=1):

        page_text = page.get_text()

        extracted_text += page_text + "\n"

        print(f"Successfully read page {page_number}")

    # Close the PDF
    document.close()

    # Create output folder if it doesn't exist
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Save extracted text
    OUTPUT_PATH.write_text(
        extracted_text,
        encoding="utf-8"
    )

    print("\nResume extraction completed!")
    print(f"Total characters: {len(extracted_text)}")
    print(f"Output saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    extract_resume_text()
