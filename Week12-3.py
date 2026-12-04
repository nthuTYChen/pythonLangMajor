import math, spacy  # Import the math module and spaCy library (math is not used elsewhere in this script).

# Store a positive movie review as a string.
pos_comm = "This thriller is tense, gripping, and consistently engaging, with clever twists and strong performances that keep the suspense high. The final reveal is genuinely satisfying, leaving you with that rare feeling of having watched something smart, thrilling, and carefully crafted."

# Store a negative movie review as a string.
neg_comm = "This thriller starts with promise but quickly becomes boring and predictable. The suspense feels weak and repetitive, the characters are flat, and the final twist is so disappointing that it makes the entire messy story feel like a complete waste."

# Load spaCy's small English language model.
spacy_en = spacy.load("en_core_web_sm")

# Define a function to tokenize a text and return its unique content-word lemmas.
def tokenizer(text):
    # Process the input text using the spaCy language model.
    text_processed = spacy_en(text)

    # Create an empty list to store the selected lemmas.
    all_tokens = []

    # Examine each token in the processed text.
    for token in text_processed:

        # Exclude punctuation, symbols, and stop words.
        if not(token.pos_ == "PUNCT" or token.pos_ == "SYM" or token.is_stop):

            # Add the token's lemma (dictionary form) to the list.
            all_tokens.append(token.lemma_)

    # Convert the list to a set to remove duplicate lemmas, then return it.
    return set(all_tokens)

# Define a function to calculate the normalized term frequency (TF) of each unique token.
def get_tf(doc, uniq_token):

    # Create an empty dictionary to store the TF values.
    tf_dict = {}

    # Process the input document using spaCy.
    doc_processed = spacy_en(doc)

    # Calculate the TF value for each unique token.
    for target_token in uniq_token:

        # Initialize the occurrence count for the target token.
        count = 0

        # Initialize the total number of tokens in the document.
        length_count = 0

        # Examine every token in the processed document.
        for token in doc_processed:

            # Increase the total token count by one.
            length_count += 1

            # Check whether the current token's lemma matches the target token.
            if target_token == token.lemma_:

                # Increase the occurrence count if the lemmas match.
                count += 1

        # Print the target token and its raw count for inspection (currently disabled).
        # print(target_token + " / " + str(count))

        # Calculate normalized TF by dividing the target token's count by the total token count.
        tf_dict[target_token] = count / length_count

    # Return the dictionary containing each token and its TF value.
    return tf_dict

# Extract the unique content-word lemmas from the positive review.
pos_tokens = tokenizer(pos_comm)

# Print the positive review's unique lemmas in alphabetical order (currently disabled).
# print(sorted(pos_tokens))

# Calculate the normalized TF values for the positive review's unique lemmas.
pos_tf = get_tf(pos_comm, pos_tokens)

# Extract the unique content-word lemmas from the negative review.
neg_tokens = tokenizer(neg_comm)

# Calculate the normalized TF values for the negative review's unique lemmas.
neg_tf = get_tf(neg_comm, neg_tokens)

# Print the positive review's term-frequency dictionary.
# print(pos_tf)

# Print the negative review's term-frequency dictionary.
# print(neg_tf)

# Most of the tfs are similar because in the two sample strings each word type
# appears only once.