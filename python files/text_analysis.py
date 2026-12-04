'''I want this to pull the following information from the texts::
    - TTR
    - Total word count
    - Average word length
    - Highlight "windows" throughout the texts (to understand how authors throughout different periods are using an architectural feature to develop the story.
        - Number of instances that "window" appears. Obtain a numerical value for how many times "window" appears in the text.
        - Extract all sentences where "window" appears.
    - Collocations including windows/sentences with window in it? paragraph with window? 10-grams? 
        - What if I look at 9-grams with the word window at the center, and remove all common words to see which words are most frequently used around it?'''

# STEP 1: NECESSARY PACKAGES AND QUERY TERM SETS
import re
import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
from nltk.tokenize.punkt import PunktSentenceTokenizer, PunktParameters

window_words = {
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
#This produces a list of all the words in the text, exluding metadata and section titles. The required input is the file name of the text file.
def get_wrds(file):
    import string
    import re

    with open(f"text files/{file}.txt", encoding="utf-8") as f:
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
def ttr(word_lst):
    unique_words = []
    for word in word_lst:
        if word not in unique_words:            # If 'word' is not in 'unique_words',
            unique_words.append(word)           # Append 'word' to 'unique_words'.    
    ttr = len(unique_words)/len(word_lst)
    return ttr

#This finds the total word count in the text, excluding metadata and section titles
def word_ct(word_lst):
    count = len(word_lst)
    return count

def avg_word_len(word_lst):
    for word in word_lst:
        word_lst.append(len(word))
    avg = sum(word_lst)/len(word_lst)
    return avg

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

def term_grams(word_lst):
    # Finding 9-grams with query word at center, making a list/tuple (idk) of what words are most often around the query word (although this would remove common words/function words)
    pass

#This produces a list of all the sentences in the text, excluding chapter/section titles and metadata.
def get_sent(file_name):
    fpath = f"text files/{file_name}.txt"
    
    with open(fpath, encoding="utf-8") as f:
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
def term_sent(file_name, term_set):
    sentences = get_sent(file_name)
    term_sentences = []

    for sent in sentences:
        words_in_sent = set(re.findall(r"\b[a-z]+\b", sent.lower()))                            # Extract lowercase whole words from the sentence
        if words_in_sent & term_set:                                                            # Keep the sentence if any word in it matches a word in term_set
            term_sentences.append(sent)

    return term_sentences

#This produces a list of all the sentences that include a word from a specified term set, along with the two sentences before and after each match.
#The required input is a file name and a predefined term set.
def sent_collocations(file_name, term_set):
    collocations = []
    sentences = get_sent(file_name)

    for i, sent in enumerate(sentences):
        words_in_sent = set(re.findall(r"\b[a-z]+\b", sent.lower()))
        if words_in_sent & term_set:
            start = max(0, i - 2)
            end = i + 3  # +3 because slice end index is exclusive (captures i+1 and i+2)
            collocations.append(" ".join(sentences[start:end]))

    return collocations


# STEP 3: ANALYSIS COMMANDS


# STEP 4: THE ACTUAL CODE


# STEP 5: SAVING DATA TO A CSV.