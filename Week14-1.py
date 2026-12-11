import spacy  # Import spaCy for natural language processing.

# Open the file containing the Rotten Tomatoes training comments.
rt_training = open("sources/rotten_tomatoes_training_comments.txt", encoding = "utf-8")

# Open the file containing the corresponding training labels.
rt_training_labels = open("sources/rotten_tomatoes_training_labels.txt", encoding = "utf-8")

# Create an empty set to collect all unique lemmas from the training comments.
bag_of_words = set()

# Load spaCy's small English language model.
spacy_en = spacy.load("en_core_web_sm")

# Define a function to preprocess and tokenize an individual comment.
def line_process(comment):

    # Create an empty list to store the cleaned tokens.
    comment_token_clean = []

    # Remove leading and trailing whitespace (including line breaks "\n",
    # then process the comment with spaCy.
    comment_tokens = spacy_en(comment.strip())

    # Examine each token in the processed comment.
    for token in comment_tokens:

        # Exclude punctuation, symbols, and stop words.
        if not (token.pos_ == "PUNCT" or token.pos_ == "SYM" or token.is_stop):

            # Append the token's lemma (dictionary form) to the cleaned token list.
            comment_token_clean.append(token.lemma_)

        # Print the lemma of the current token (currently disabled).
        # print(token.lemma_)

    # Print the cleaned token list (currently disabled).
    # print(comment_token_clean)

    # Return the list of cleaned lemmas.
    return comment_token_clean

# Create an empty list to store the tokenized training comments.
all_processed_training = []

# Read the training comments one line at a time.
for comment in rt_training:

    # Preprocess the current comment and obtain its cleaned lemmas.
    training_tokens = line_process(comment)

    # Add the processed comment (a list of lemmas) to the collection.
    all_processed_training.append(training_tokens)

    # Add the comment's lemmas to the bag of words using update(), since it is a list.
    # This is different from add(), which is used to add ONE string to a set.
    # As usual, the set automatically removes duplicate words across all comments.
    bag_of_words.update(training_tokens)

# Print the first five processed training comments (currently disabled).
# print(all_processed_training[:5])

# Print all unique lemmas in alphabetical order (currently disabled).
# print(sorted(bag_of_words))

# Convert the bag-of-words set into an alphabetically sorted list.
# This list establishes a consistent feature order for all comments.
bag_of_words_list = sorted(bag_of_words)

# Define a function to convert a list of processed comments into numerical feature vectors.
# For each list of token lemmas from a comment, check and encode how many times each item in the
# bag of words appears in the list.
def encode_bag_of_words(comments_list):

    # Create an empty list to store the encoded comments.
    comments_encoded = []

    # Process each comment (represented as a list of lemmas).
    for li in comments_list:

        # Create an empty list to store the current comment's numerical features.
        current_comment_code = []

        # Examine every word in the complete bag of words.
        for word in bag_of_words_list:

            # Print the number of occurrences of the current word (currently disabled).
            # print(li.count(word))

            # Count how many times the current word occurs in this comment.
            word_count = li.count(word)

            # Append the word's frequency to the current comment's feature vector.
            current_comment_code.append(word_count)

        # Print the current comment's feature vector (currently disabled).
        # print(current_comment_code)

        # Add the completed feature vector to the collection.
        comments_encoded.append(current_comment_code)

    # Return the numerical representations of all comments.
    return comments_encoded

# Convert all processed training comments into bag-of-words feature vectors.
rt_training_code = encode_bag_of_words(all_processed_training)

# Read the entire training-label file as a single string.
rt_training_labels_text = rt_training_labels.read()

# Split the label string at newline characters to create a list of labels.
rt_training_labels_lines = rt_training_labels_text.split("\n")

# Print the first five training labels (currently disabled).
#print(rt_training_labels_lines[:5])

# Create an empty list to store the labels as integers.
rt_training_labels_processed = []

# Convert each training label from a string into an integer.
for label in rt_training_labels_lines:

    # Convert the current label into an integer.
    label_num = int(label)

    # Add the integer label to the processed-label list.
    rt_training_labels_processed.append(label_num)

# Print the first five processed training labels (currently disabled).
# print(rt_training_labels_processed[:5])

# Import LogisticRegression from scikit-learn.
from sklearn.linear_model import LogisticRegression

# Create and train a logistic regression classifier.
# max_iter sets the maximum number of optimization iterations.
# random_state ensures reproducibility where randomness is involved.
comment_model = LogisticRegression(max_iter = 100, random_state = 42).fit(rt_training_code, rt_training_labels_processed)

# Open the file containing the Rotten Tomatoes test comments.
rt_test = open("sources/rotten_tomatoes_test_comments.txt", encoding = "utf-8")

# Open the file containing the corresponding test labels.
rt_test_labels = open("sources/rotten_tomatoes_test_labels.txt", encoding = "utf-8")

# Create an empty list to store the processed test comments.
all_processed_test = []

# Read the test comments one line at a time.
for comment in rt_test:

    # Preprocess the current test comment using the same function as for training data.
    test_tokens = line_process(comment)

    # Add the processed comment to the test-comment collection.
    all_processed_test.append(test_tokens)

# Print the first processed test comment (currently disabled).
# print(all_processed_test[0])

# Convert the processed test comments into numerical feature vectors.
# The same training vocabulary and feature order are used.
rt_test_code = encode_bag_of_words(all_processed_test)

# Print the first test comment's feature vector (currently disabled).
# print(rt_test_code[0])

# Read the entire test-label file as a single string.
rt_test_labels_text = rt_test_labels.read()

# Split the label string at newline characters to create a list of test labels.
rt_test_labels_lines = rt_test_labels_text.split("\n")

# Create an empty list to store the test labels as integers.
rt_test_labels_processed = []

# Convert each test label from a string into an integer.
for label in rt_test_labels_lines:

    # Convert the current label into an integer.
    label_num = int(label)

    # Add the integer label to the processed test-label list.
    rt_test_labels_processed.append(label_num)

# Print the first five processed test labels (currently disabled).
# print(rt_test_labels_processed[:5])

# Use the trained logistic regression model to predict the labels of the test comments.
predict_res = comment_model.predict(rt_test_code)

# The output is a "NumPy" array of predictions, so we need to convert it into a regular Python list.
predict_res_list = predict_res.tolist()

# Print the first five predicted labels (currently disabled).
# print(predict_res_list[:5])

# Pair each predicted label with its corresponding actual test label.
# zip() creates pairs in order and stops at the shorter of the two lists.
predict_vs_actual = zip(predict_res_list, rt_test_labels_processed)

# Initialize the number of correctly classified test comments at zero.
correct_n = 0

# Compare each predicted label with its actual label.
for predicted, actual in predict_vs_actual:

    # Print whether the prediction is correct (currently disabled).
    # print(predicted == actual)

    # Check whether the predicted label matches the actual label.
    if predicted == actual:

        # Increase the correct-prediction count by one.
        correct_n += 1

# Calculate accuracy as the number of correct predictions divided by the number of predictions.
acc_prob = correct_n / len(predict_res_list)

# Print the classification accuracy (currently disabled).
# print(acc_prob)