import spacy  # Import spaCy, a natural language processing library.

# Load spaCy's small pretrained English language model.
# The model must be installed in the Python environment before it can be loaded.
spacy_en = spacy.load("en_core_web_sm")

# Assign a sample English sentence to a string variable.
sample_str = "Mary likes John because of his good personality."

# Process the sentence using the loaded spaCy model.
# The result is a Doc object containing tokens and their linguistic annotations.
sample_str_processed = spacy_en(sample_str)

# Loop through all tokens in the processed sentence.
for token in sample_str_processed:

    # Print four properties of the current token, separated by " / ".
    # token.text: the original text of the token.
    # token.pos_: the token's part-of-speech tag (e.g., NOUN, VERB, ADJ).
    # token.lemma_: the token's lemma (canonical dictionary form).
    # token.is_stop: True if the token is recognized as a stop word; otherwise False.
    # str() converts the Boolean value (True or False) into a string for concatenation.
    print(token.text + " / " + token.pos_ + " / " + token.lemma_ + " / " + str(token.is_stop))

# Loop through all tokens in the processed sentence again.
for token in sample_str_processed:

    # Check whether the current token has the part-of-speech tag "ADJ" (adjective).
    if token.pos_ == "ADJ":

        # Print the original text of the token if it is an adjective.
        print(token.text)