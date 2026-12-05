def get_wrds(file):
    import string
    import re

    with open(f"text files/{file}.txt", encoding="utf-8") as f:
        text = f.read()

    if "-----" in text:  # 1. Keep only the text AFTER the first "-----" divider
        text = text.split("-----", 1)[1]

    # 2. Remove chapter/section headings before stripping punctuation
    heading_pattern = re.compile(
        r"^(PART\s+[A-Z0-9]+|CHAPTER\s+[IVXLCDM0-9]+|"
        r"(One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|"
        r"Eleven|Twelve|Thirteen|Fourteen|Fifteen|Sixteen|Seventeen|Eighteen|Nineteen|"
        r"Twenty|Thirty|Forty|Fifty)(-[a-z]+)?)$",
        re.IGNORECASE,
    )

    clean_lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if heading_pattern.match(stripped):  # Skip the line if it matches a chapter/part heading
            continue
        clean_lines.append(stripped)

    text = " ".join(clean_lines)  # Rejoin the clean lines with spaces

    # 3. Remove punctuation, lowercase, and split into words
    text = text.translate(str.maketrans("", "", string.punctuation)).lower()
    word_lst = text.split()

    print(word_lst[0:20])


get_wrds("janeeyre")