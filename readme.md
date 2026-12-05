# Window Imagery & Lexical Analysis in Victorian and Modernist Fiction

## Project Description & Purpose
This program performs computational text analysis on a corpus of Victorian and Modernist literary works to examine lexical complexity and the motif of windows. Specifically, the script extracts:
* **Type-Token Ratio (TTR):** A measure of lexical diversity within each text.
* **Total Word Count:** The overall length of the analyzed work.
* **Average Word Length:** The mean character count per word.
* **"Window" Term Frequency:** The raw count of mentions of "window" and related lexical terms (e.g., *curtain*, *pane*), alongside their relative frequency compared to the total word count.
* **Contextual Collocates (Top Nouns & Adjectives):** The top five most frequent nouns and adjectives appearing in the same sentences as the target window terms. This is achieved by isolating all sentences containing a target keyword and tallying parts of speech while filtering out function/stop words (such as *"the"* or *"it"*).

## Corpus / File Manifest
This project analyzes texts across the Victorian and Modernist literary periods:
* `jane_eyre.txt` — *Jane Eyre* by Charlotte Brontë (1847, Victorian)
* `agnes_grey.txt` — *Agnes Grey* by Anne Brontë (1847, Victorian)
* `ice_palace.txt` — *"The Ice Palace"* by F. Scott Fitzgerald (1920, Modernist)
* `may_day.txt` — *"May Day"* by F. Scott Fitzgerald (1920, Modernist)
* `mrs_dalloway.txt` — *Mrs. Dalloway* by Virginia Woolf (1925, Modernist)
* `main.py` — *(Update with your script's filename)* The primary analysis script.

## Installation & Requirements
To run this project locally, ensure you have Python installed along with the required natural language processing libraries (e.g., NLTK or spaCy):

```bash
# Clone the repository (if applicable)
git clone <repository-url>
cd <project-directory>

# Install dependencies
pip install nltk spacy
```

## Usage
1. Place the plain-text (`.txt`) files of the literary works into the designated input directory (e.g., `/texts`).
2. Run the analysis script from your terminal:

```bash
python main.py
```

3. Review the output in the console or generated `.csv` / `.txt` results file.

## Methodology & Known Limitations
* **Part-of-Speech (POS) Tagging:** Sentence-level co-occurrence relies on automated POS tagging to separate nouns and adjectives from function words. Archaic spellings or poetic syntax (particularly in 19th-century texts) may occasionally affect tagging accuracy.
* **Text Cleaning:** Project Gutenberg headers, footers, and chapter titles should be stripped prior to running the script to avoid skewing word counts and TTR metrics.

## Credits & Contact
* **Author:** [Your Name / GitHub Handle]
* **Course / Context:** [Optional: Course Name or Research Project Title]
* **License:** This project is available for educational and research purposes under the [MIT License](https://opensource.org/licenses/MIT).