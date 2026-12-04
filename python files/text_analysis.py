'''I want this to pull the following information from the texts::
    - TTR
    - Total word count
    - Average word length
    - Highlight "windows" throughout the texts (to understand how authors throughout different periods are using an architectural feature to develop the story.
        - Number of instances that "window" appears. Obtain a numerical value for how many times "window" appears in the text.
        - Extract all sentences where "window" appears.
    - Collocations including windows/sentences with window in it? paragraph with window? 10-grams? 
        - What if I look at 9-grams with the word window at the center, and remove all common words to see which words are most frequently used around it?'''

# STEP 1: CLEANING/ORGANIZING THE TEXT FILES


# STEP 2: FUNCTION DEFINITIONS
query = "window"  # What architectural word/feature are we looking for in the text?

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
    "glare", "reflection", "raindrops", "streaks", "shattered",

    # Actions & Atmosphere
    "peek", "peeking", "peeked", "peep", "peeping", "peer", "peering", "peered",
    "gaze", "gazing", "gazed", "sunbeam", "sunbeams", "sunlight", "moonlight", 
    "breeze", "draft", "drafty", "ajar", "overlook", "overlooking", "overlooked"
}

def ttr(word_lst):
    unique_words = []
    for word in word_lst:
        if word not in unique_words:            # If 'word' is not in 'unique_words',
            unique_words.append(word)           # Append 'word' to 'unique_words'.    
    ttr = len(unique_words)/len(word_lst)
    return ttr

def word_ct(word_lst):
    count = len(word_lst)
    return count

def avg_word_len(word_lst):
    for word in word_lst:
        word_lst.append(len(word))
    avg = sum(word_lst)/len(word_lst)
    return avg
    
def get_term_ct(word_lst):
    term_lst = []
    for word in word_lst:
        term_lst.append(word)
    count = len(term_lst)
    return count

def term_sent(file):
# Define the variable/item whose definition is the instance count of the query word in the text
# Define the list with all the sentences here
    pass

def term_grams(word_lst):
    # Finding 9-grams with query word at center, making a list/tuple (idk) of what words are most often around the query word (although this would remove common words/function words)
    pass


# STEP 3: ANALYSIS COMMANDS


# STEP 4: THE ACTUAL CODE


# STEP 5: SAVING DATA TO A CSV.