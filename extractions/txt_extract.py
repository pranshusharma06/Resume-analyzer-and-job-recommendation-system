
def extract_txt(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        return text

    except Exception as e:
        print("Error extracting TXT file:", e)
        return None
