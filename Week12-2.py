# This is simply the recreation of Week11-1.py, but with the English
# spacy model that helps identify just adjectives and adverbs, which could
# be more crucial for detecting positivity and negativity.

# GENERAL FLOW OF THE SCRIPT:
# 1. Load spaCy's pretrained English language model.
# 2. Read positive and negative movie-review training comments.
# 3. Process each comment using spaCy:
#       - Identify adjectives (ADJ) and adverbs (ADV).
#       - Extract their lemmas rather than their original word forms.
#       - Store the extracted lemmas in separate positive and negative lists.
# 4. Convert the two lists into sets and identify adjectives/adverbs shared
#    by both training collections.
# 5. Remove the shared items to obtain positive-specific and negative-specific
#    adjectives/adverbs.
# 6. Read the test comments and classify each comment:
#       - Count how many positive-specific adjectives/adverbs it contains.
#       - Count how many negative-specific adjectives/adverbs it contains.
#       - Predict "pos", "neg", or "neut" based on which count is larger.
# 7. Compare the predictions with the expected labels:
#       - The first 160 comments are assumed to be positive.
#       - The remaining 160 comments are assumed to be negative.
# 8. Calculate and print the classification accuracy.

import spacy  # Import spaCy for natural language processing.

# Load spaCy's small pretrained English language model.
spacy_en = spacy.load("en_core_web_sm")

# Create an empty list to store adjective and adverb lemmas from positive comments.
pos_adjadv = []

# Create an empty list to store adjective and adverb lemmas from negative comments.
neg_adjadv = []

# Create an empty list to store the predicted labels of test comments.
comp_res = []

# Define a function to open a text file and return its file object.
def file_loader(filename):

    # Open the specified file in the sources folder using UTF-8 encoding.
    text_reader = open("sources/" +  filename, encoding = "utf-8")

    # Return the file object so that other parts of the script can read its contents.
    return text_reader

# Define a function to extract adjective and adverb lemmas from a comment.
def tokenizer(comment):

    # Process the comment using spaCy and obtain a Doc object.
    comment_processed = spacy_en(comment)

    # Create an empty set to store adjective and adverb lemmas.
    # A set automatically removes duplicate items within the same comment.
    comment_adjadv = set()

    # Loop through all tokens identified by spaCy in the comment.
    for token in comment_processed:

        # Check whether the token is an adjective (ADJ) or an adverb (ADV).
        if token.pos_ == "ADJ" or token.pos_ == "ADV":

            # Add the token's lemma to the set.
            # Using lemma_ groups different inflectional forms under the same lemma.
            comment_adjadv.add(token.lemma_)

    # Return the set of adjective and adverb lemmas extracted from the comment.
    return comment_adjadv

# Define a function to extract adjective and adverb lemmas and add them
# to the appropriate training list.
def add_tokens(comment, comment_type):

    # Tokenize the comment and obtain its set of adjective and adverb lemmas.
    comment_adjadv_set = tokenizer(comment)

    # Check whether the comment belongs to the positive training collection.
    if comment_type == "pos":

        # Convert the set into a list and add its elements to the positive list.
        pos_adjadv.extend(list(comment_adjadv_set))

    # If the comment is not positive, add its elements to the negative list.
    else:
        neg_adjadv.extend(list(comment_adjadv_set))

# Define a function to classify one test comment.
def comp_comm(comment):

    # Extract the adjective and adverb lemmas from the test comment.
    comment_adjadv_set = tokenizer(comment)

    # Find the lemmas shared by the test comment and the positive-specific training set.
    found_pos_adjadv = set.intersection(comment_adjadv_set, pos_adjadv_final)

    # Find the lemmas shared by the test comment and the negative-specific training set.
    found_neg_adjadv = set.intersection(comment_adjadv_set, neg_adjadv_final)

    # Print the number of positive-specific and negative-specific matches (currently commented out).
    # print(str(len(found_pos_adjadv)) + " / " + str(len(found_neg_adjadv)))

    # If the comment contains more positive-specific lemmas, classify it as positive.
    if len(found_pos_adjadv) > len(found_neg_adjadv):

        # Print the positive prediction for inspection (currently commented out).
        # print("pos")

        # Add the positive prediction to the results list.
        comp_res.append("pos")

    # If the comment contains more negative-specific lemmas, classify it as negative.
    elif len(found_neg_adjadv) > len(found_pos_adjadv):

        # Print the negative prediction for inspection (currently commented out).
        # print("neg")

        # Add the negative prediction to the results list.
        comp_res.append("neg")

    # If both categories have the same number of matches, classify the comment as neutral.
    # This also applies when neither category has any matching lemmas.
    else:

        # Print the neutral prediction for inspection (currently commented out).
        #print("neut")

        # Add the neutral prediction to the results list.
        comp_res.append("neut")


# Load the file containing positive training comments.
pos_comm = file_loader("movie_comments_pos_training.txt")

# Read the first line of the positive training file and process it as a positive comment.
# This example is currently commented out and is therefore not executed.
#pos_comm_sample_tokens = add_tokens(pos_comm.readline(), "pos")

# Read the positive training file one comment at a time.
for comment in pos_comm:

    # Extract adjective and adverb lemmas and add them to the positive training list.
    add_tokens(comment, "pos")

# Print the sorted positive adjective/adverb list for inspection (currently commented out).
# print(sorted(pos_adjadv))

# Load the file containing negative training comments.
neg_comm = file_loader("movie_comments_neg_training.txt")

# Read the negative training file one comment at a time.
for comment in neg_comm:

    # Extract adjective and adverb lemmas and add them to the negative training list.
    add_tokens(comment, "neg")

# Print the sorted negative adjective/adverb list for inspection (currently commented out).
# print(sorted(neg_adjadv))

# Convert the positive list into a set to remove duplicates across all positive comments.
pos_adjadv_set = set(pos_adjadv)

# Convert the negative list into a set to remove duplicates across all negative comments.
neg_adjadv_set = set(neg_adjadv)

# Find the adjective/adverb lemmas that occur in both training collections.
common_adjadv = set.intersection(pos_adjadv_set, neg_adjadv_set)

# Print the sorted shared lemmas for inspection (currently commented out).
# print(sorted(common_adjadv))

# Remove shared lemmas from the positive set to retain positive-specific lemmas.
pos_adjadv_final = pos_adjadv_set - common_adjadv

# Remove shared lemmas from the negative set to retain negative-specific lemmas.
neg_adjadv_final = neg_adjadv_set - common_adjadv

# Print the sorted positive-specific lemmas for inspection (currently commented out).
# print(sorted(pos_adjadv_final))

# Print the sorted negative-specific lemmas for inspection (currently commented out).
# print(sorted(neg_adjadv_final))

# Load the standard movie-review test file (currently commented out).
# test_comm = file_loader("movie_comments_test.txt")

# Load the file containing Rotten Tomatoes test comments.
test_comm = file_loader("rotten_tomatoes_test_comments.txt")

# Read the test file one comment at a time.
for comment in test_comm:

    # Classify the current comment and append its predicted label to comp_res.
    comp_comm(comment)

# Print the complete list of predicted labels (currently commented out).
# print(comp_res)

# Initialize a counter for the number of correct predictions.
correct_n = 0

# Loop through the indices from 0 to 319 (320 comments in total).
for index in range(0, 320):

    # Print the current index for inspection (currently commented out).
    # print(index)

    # Assume that the first 160 comments (indices 0–159) are positive.
    # Count the prediction as correct if it is "pos".
    if index < 160 and comp_res[index] == "pos":
        correct_n += 1

    # Assume that the remaining 160 comments (indices 160–319) are negative.
    # Count the prediction as correct if it is "neg".
    elif index >= 160 and comp_res[index] == "neg":
        correct_n += 1

# Calculate and print the classification accuracy.
# Divide the number of correct predictions by the total number of test comments (320).
print(correct_n / 320)