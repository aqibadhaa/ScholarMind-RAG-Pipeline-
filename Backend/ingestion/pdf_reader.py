import fitz 

def extract_text_by_page(pdf_path: str) -> list:
    reader = fitz.open(pdf_path)

    appendedData = []
    
    for page in reader:
        text = page.get_text()

        bacaDokumen = {}
        bacaDokumen["Page"] = page.number
        bacaDokumen["Text"] = text
        appendedData.append(bacaDokumen)
    return appendedData