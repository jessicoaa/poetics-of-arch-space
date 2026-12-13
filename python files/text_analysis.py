# STEP 1: NECESSARY PACKAGES AND QUERY TERM SETS

import pathlib
import re
from collections import Counter, defaultdict
import nltk
import csv

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download("averaged_perceptron_tagger_eng", quiet=True)
from nltk.tokenize.punkt import PunktSentenceTokenizer, PunktParameters

window_words = {
    # The hardcoding was done to define the parameters of the project. 
    # In order to contridict false positives, a close reading of each text was performed.  
    
    # Direct & Types
    "window", "windows", "windowpane", "windowpanes", "windowsill", "windowsills",
    "skylight", "skylights", "porthole", "portholes", "casement", "bay", "dormer",

    # Parts
    "sill", "sills", "pane", "panes", "sash", "frame", "frames", "ledge",

    # Coverings
    "curtain", "curtains", "drape", "drapes", "drapery", "blind", "blinds", 
    "shade", "shades", "shutter", "shutters", "lace", "sheers",

    # Glass & Weather Effects
    "glass", "frosted", "stained", "fogged", "condensation", "frost", 
    "glare", "reflection",

    # Actions & Atmosphere
    #"peek", "peeking", "peeked", "peep", "peeping", "peer", "peering", "peered",
    #"gaze", "gazing", "gazed", "sunbeam", "sunbeams", "sunlight", "moonlight", 
    #"breeze", "overlook", "overlooking", "overlooked"
}

# STEP 2: FUNCTION DEFINITIONS

#This function finds the time period of the text based on the year mentioned in the metadata. It returns a string indicating the century (19th, 20th, or 21st) or "Unknown" if no year is found.
def find_time_period(file):
    with open(file, encoding="utf-8") as f:
        for line in f:
            if "-----" in line:  # Stop reading as soon as metadata ends
                break

            # Skip posting dates, update dates, and eBook IDs
            if any(word in line.lower() for word in ["posted", "update", "ebook"]):
                continue

            year_match = re.search(r"\b(1[789]\d{2}|20\d{2})\b", line)
            if year_match:
                year = int(year_match.group(1))
                if 1800 <= year < 1900:
                    return "19th Century"
                elif 1900 <= year < 2000:
                    return "20th Century"

                #uncomment to use for future projects that include literary works form the 21st century 
                #elif 2000 <= year < 2100:
                 #   return "21st Century"

    return "Unknown"
    
#This produces a list of all the words in the text, exluding metadata and section titles. The required input is the file name of the text file.
def get_words(file):
    import string
    import re

    with open(file, encoding="utf-8") as f:
        text = f.read()

    if "-----" in text:                                                                       # 1. Keep only the text AFTER the first "-----" divider
        text = text.split("-----", 1)[1]

    heading_pattern = re.compile(                                                             # 2. Remove chapter/section headings before stripping punctuation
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
        if heading_pattern.match(stripped):                                                   # Skip the line if it matches a chapter/part heading
            continue
        clean_lines.append(stripped)

    text = " ".join(clean_lines)                                                              # Rejoin the clean lines with spaces

    text = text.translate(str.maketrans("", "", string.punctuation)).lower()                  # 3. Remove punctuation, lowercase, and split into words
    word_lst = text.split() 

    return word_lst 

#This produces the type-token ratio for the words in the story.
def get_ttr(word_lst):
    unique_words = []
    for word in word_lst:
        if word not in unique_words:            # If 'word' is not in 'unique_words',
            unique_words.append(word)           # Append 'word' to 'unique_words'.    
    ttr = len(unique_words)/len(word_lst)
    return ttr

#This finds the total word count in the text, excluding metadata and section titles
def get_word_count(word_lst):
    count = len(word_lst)
    return count

def get_avg_word_length(word_lst):
    word_lengths = []
    for word in word_lst:
        word_lengths.append(len(word))
    return sum(word_lengths) / len(word_lengths)

#This produces a count of all the words in the text that refer to windows.  
#The required input is the word list of the text file and the predefined term set. In this case, that term set points to windows   
def get_term_ct(word_lst, term_set):
    term_lst = []
    for word in word_lst:
        if word in term_set:
            term_lst.append(word)
        else:
            continue
    count = len(term_lst)
    return count

#This produces a list of all the sentences in the text, excluding chapter/section titles and metadata.
def get_sent(file_name):
    with open(file_name, encoding="utf-8") as f:
        raw_text = f.read()
        
    if "-----" in raw_text:                                                # 1. Keep only the text AFTER the first "-----" divider
        story_text = raw_text.split("-----", 1)[1]
    else:
        story_text = raw_text

    heading_pattern = re.compile(                                          # 2. Remove chapter/section headings before tokenizing
        r"^(PART\s+[A-Z0-9]+|CHAPTER\s+[IVXLCDM0-9]+|"                     # Matches lines like: "PART ONE", "CHAPTER III", "One", "Twenty-two", etc.
        r"(One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|"
        r"Eleven|Twelve|Thirteen|Fourteen|Fifteen|Sixteen|Seventeen|Eighteen|Nineteen|"
        r"Twenty|Thirty|Forty|Fifty)(-[a-z]+)?)$",
        re.IGNORECASE
    )

    clean_lines = []
    for line in story_text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if heading_pattern.match(stripped):                                # Skip the line if it matches a chapter/part heading
            continue
        clean_lines.append(stripped)

    clean_text = " ".join(clean_lines)                                     # Rejoin the clean paragraphs with spaces so Punkt tokenizes sentences smoothly
        
    abbreviations = []                                                     # 3. Load abbreviations and tokenize
    with open('data/abbreviations.txt', encoding="utf-8") as f:
        for line in f:
            abbreviations.append(line.strip()[:-1])
            
    punkt_param = PunktParameters()
    punkt_param.abbrev_types = set(abbreviations)
    sent_tokenizer = PunktSentenceTokenizer(punkt_param)
    
    sentences = sent_tokenizer.tokenize(clean_text)
    return sentences

#This produces a list of all the sentences that include a word from a specified term set. 
#The required input is a file name and a predefined term set.
def get_term_sent(file_name, term_set):
    sentences = get_sent(file_name)
    term_sentences = []

    for sent in sentences:
        words_in_sent = set(re.findall(r"\b[a-z]+\b", sent.lower()))                            # Extract lowercase whole words from the sentence
        if words_in_sent & term_set:                                                            # Keep the sentence if any word in it matches a word in term_set
            term_sentences.append(sent)

    return term_sentences

#This function finds the most common nouns and adjectives that appear in sentences containing the word "window", excluding common function words. It returns the top 5 nouns and adjectives along with their counts.
#It ended up not having enough data to be useful, so I commented it out. I may come back to it later if I can find a better way to get more data.
#def common_term_bigrams(file_name):
    with open("data/function_words.txt", encoding="utf-8") as f:
        func_words = set(re.findall(r"\b[a-z]+\b", f.read().lower()))

    target_terms = {"window", "windows"}
    term_sent = get_term_sent(file_name, target_terms)
    trigram_counts = Counter()

    for sent in term_sent:
        words = re.findall(r"\b[a-z]+(?:'[a-z]+)?\b", sent.lower())

        for w1, w2, w3 in nltk.trigrams(words):
            # Exactly ONE word is "window" or "windows", and NEITHER is a function word
            if (w1 in target_terms) != (w2 in target_terms) and (w1 not in func_words and w2 not in func_words):
                trigram_counts[(w1, w2, w3)] += 1

    return trigram_counts.most_common(5)

#This function finds the most common nouns and adjectives that appear in sentences containing the word "window", excluding common function words. It returns the top 5 nouns and adjectives along with their counts.
def find_common_pos(file_name):
    # 1. Load function words and add "window" to the excluded set
    with open("data/function_words.txt", encoding="utf-8") as f:
        excluded_words = set(re.findall(r"\b[a-z]+\b", f.read().lower()))

    target_terms = {"window"}
    excluded_words.update(target_terms, window_words)

    # 2. Retrieve sentences containing "window"
    term_sent = get_term_sent(file_name, target_terms)
    noun_counts = Counter()
    adj_counts = Counter()

    for sent in term_sent:
        # Tokenize words and tag their parts of speech in sentence context
        words = re.findall(r"\b[a-z]+\b", sent.lower())
        tagged_words = nltk.pos_tag(words)

        for word, tag in tagged_words:
            if word in excluded_words:
                continue

            # Noun tags: NN (singular), NNS (plural), NNP (proper singular), NNPS (proper plural)
            if tag.startswith("NN"):
                noun_counts[word] += 1
            # Adjective tags: JJ (base), JJR (comparative), JJS (superlative)
            elif tag.startswith("JJ"):
                adj_counts[word] += 1

    return noun_counts, adj_counts

# STEP 3: ANALYZING TEXTS 

def analyze_data_file(file):
    fpath = pathlib.Path(file)
    word_lst = get_words(file)

    ttr = get_ttr(word_lst)
    wd_ct = get_word_count(word_lst)
    wd_len = get_avg_word_length(word_lst)

    results = {
        'Files': fpath.name,
        'TTR': round(ttr, 2),
        'Word Count': wd_ct,
        'Average Word Length': round(wd_len, 2),
    }

    return results, ttr, wd_len

def analyze_pos_file(file):
    fpath = pathlib.Path(file)
    word_lst = get_words(file)
    wd_ct = get_word_count(word_lst)

    time_period = find_time_period(file)
    term_ct = get_term_ct(word_lst, window_words)
    term_freq = term_ct / wd_ct
    noun_counts, adj_counts = find_common_pos(file)  # Returns full Counter objects

    results = {
        'Files': fpath.name,
        'Time Period': time_period,
        'Term Count': term_ct,
        'Term Frequency': f"{term_freq:.2%}",
        'Common Nouns': noun_counts.most_common(5),
        'Common Adjectives': adj_counts.most_common(5),
    }

    # Return raw numeric freq and Counters so analyze_a_corpus can average/combine them
    return results, term_freq, noun_counts, adj_counts

def save_results(list_of_results, csv_fpath):
    is_header = True
    with open(csv_fpath, mode="w", newline="", encoding="utf-8") as fout:         # Open 'csv_path'.
        writer = csv.writer(fout)              # Create a csv writer object.
        
        for results in list_of_results:        # For each set of results in 'list_of_results'.
            if is_header:
                header_row = results.keys()    # Create a list of header items.
                writer.writerow(header_row)    # Write the hader items.            
                is_header = False
            row = results.values()
            writer.writerow(row)               # Write the values.

def analyze_a_corpus(folder, data_csv_fpath=None, pos_csv_fpath=None):
    grouped_data = defaultdict(list)
    grouped_pos = defaultdict(list)

    folder_path = pathlib.Path(folder)
    files = sorted(folder_path.glob("*.txt"))

    for file_path in files:
        print("file_path =", file_path)
        results_data, raw_ttr, raw_wd_len = analyze_data_file(file_path)
        results_pos, raw_freq, noun_counts, adj_counts = analyze_pos_file(file_path)

        period = results_pos['Time Period']
        grouped_data[period].append((results_data, raw_ttr, raw_wd_len))
        grouped_pos[period].append((results_pos, raw_freq, noun_counts, adj_counts))

    # --- Build final rows for DATA CSV ---
    final_data_rows = []
    for period in sorted(grouped_data.keys()):
        items = grouped_data[period]
        n = len(items)

        total_ttr = 0.0
        total_wd_ct = 0
        total_wd_len = 0.0

        for res_dict, raw_ttr, raw_wd_len in items:
            final_data_rows.append(res_dict)
            total_ttr += raw_ttr
            total_wd_ct += res_dict['Word Count']
            total_wd_len += raw_wd_len

        group_row = {
            'Files': 'group summary',
            'TTR': round(total_ttr / n, 2),
            'Word Count': round(total_wd_ct / n, 2),
            'Average Word Length': round(total_wd_len / n, 2),
        }
        final_data_rows.append(group_row)
        final_data_rows.append({key: '' for key in group_row.keys()})

    # --- Build final rows for POS CSV ---
    final_pos_rows = []
    for period in sorted(grouped_pos.keys()):
        items = grouped_pos[period]
        n = len(items)

        total_term_ct = 0
        total_term_freq = 0.0
        combined_nouns = Counter()
        combined_adjs = Counter()

        for res_dict, raw_freq, n_cnt, a_cnt in items:
            final_pos_rows.append(res_dict)
            total_term_ct += res_dict['Term Count']
            total_term_freq += raw_freq
            combined_nouns.update(n_cnt)
            combined_adjs.update(a_cnt)

        group_row = {
            'Files': 'group summary',
            'Time Period': period,
            'Term Count': round(total_term_ct / n, 2),
            'Term Frequency': f"{(total_term_freq / n):.2%}",
            'Common Nouns': combined_nouns.most_common(5),
            'Common Adjectives': combined_adjs.most_common(5),
        }
        final_pos_rows.append(group_row)
        final_pos_rows.append({key: '' for key in group_row.keys()})

    if data_csv_fpath:
        save_results(final_data_rows, data_csv_fpath)
        print(f"\nThe data results are stored in {data_csv_fpath}!")

    if pos_csv_fpath:
        save_results(final_pos_rows, pos_csv_fpath)
        print(f"The POS results are stored in {pos_csv_fpath}!\n")

    return final_data_rows, final_pos_rows

# STEP 4: SAVING DATA TO A CSV.

analyze_a_corpus(
    "text files",
    data_csv_fpath="results/results_data.csv",
    pos_csv_fpath="results/results_pos.csv"
)

