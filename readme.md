# Window Imagery & Lexical Analysis in Victorian and Modernist Fiction


## Project Description & Objective
This project aims to perform a computational text analysis on a corpus of Victorian and Modernist literary works to understand how Victorian authors and Modernist authors use the word "windows" in their writing. At its current stage, the code provides context information from the text that intends to assist researchers in recognizing patterns between a large number of texts. 

Specifically, the script extracts:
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
* `text_analysis.py` — *text_analysis* The primary analysis script.

## Credits & Contact
* **Group Members:** Jessica Adenuga, Saty Mukherjee, Isabella Nissel
* **Course:** Introduction to Computational Humanities
* **Context:**: The Poetics of Architectural Space (Final Project)
