import fitz
import os
import json
import uuid
import re

def pdf_to_jsonl() -> None:
    """
    This function reads PDF files from the source folder, extracts text from each page,
    splits text into smaller chunks and saves the result into a Json Line format.
    """
    # folder to put the source file in
    source_dir = "source_docs"
    # file where the all chunks will be saved
    output_file = "docs.jsonl"
    
    # Checks if the source folder exists
    if not os.path.exists(source_dir):
        print(f"The folder '{source_dir}' was not found.")
        print("Please create the folder and place your PDF files inside.")
        return

    # Get a list of all PDF files in the source directory
    pdf_files = [f for f in os.listdir(source_dir) if f.lower().endswith('.pdf')]

    # Checks if any PDF files were found
    if not pdf_files:
        print(f"No PDF files found in '{source_dir}'.")
        return

    # Logs the number of PDFs found
    print(f"Found {len(pdf_files)} PDFs to process")

    # Process each PDF
    all_text_chunks = []
    for pdf_filename in pdf_files:
        pdf_path = os.path.join(source_dir, pdf_filename)
        print(f"\nProcessing '{pdf_filename}'")
        
        try:
            # Open the PDF file
            doc = fitz.open(pdf_path)

            # go thru each page
            for page_num in range(doc.page_count):

                # Load the page
                page = doc.load_page(page_num)
                # Extract text from the page
                page_text = page.get_text("text").strip()

                # Basic cleaning of the text
                cleaned_text = re.sub(r'\s+', ' ', page_text).replace('-\n', '')

                # Skip pages with very little text (optional filtering)
                # if len(cleaned_text) < 50:
                #    continue

                # split text by paragraphs
                paragraphs = cleaned_text.split('\n\n')
                for para in paragraphs:
                    # if len(para.strip()) > 20: (optional to skip very short para)
                        chunk = {
                            'id': str(uuid.uuid4()),
                            'source': pdf_filename,
                            'page_number': page_num + 1,
                            'text': para.strip()
                        }
                        all_text_chunks.append(chunk)

            doc.close()
            print(f"Successfully extracted text from '{pdf_filename}'.")

        except Exception as e:
            print(f"Error processing '{pdf_filename}': {e}")

    # Write all chunks to the output JSONL file
    if not all_text_chunks:
        print("\nNo text chunks were extracted. The output file will not be created.")
        return

    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            for chunk in all_text_chunks:
                f.write(json.dumps(chunk) + '\n')

        print(f"\nSuccessfully wrote {len(all_text_chunks)} text chunks to '{output_file}'.")

    except Exception as e:
        print(f"\nError writing to output file: {e}")


if __name__ == "__main__":
    pdf_to_jsonl()