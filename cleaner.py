def clean_corpus(file_paths):
    all_lines = []

    for file_path in file_paths:
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()

            # Remove empty lines and strip spaces
            cleaned = [line.strip() for line in lines if line.strip()]

            all_lines.extend(cleaned)

    return all_lines