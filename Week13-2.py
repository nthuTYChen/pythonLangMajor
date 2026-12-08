# Import importlib to load other Python modules.
import importlib

# Import the Week12-3 module in the same working directory as week12_3,
# which contains the tokenizer() and get_tf() functions.
# These functions can be used with "week12_3.tokenizer()" and "week12_3.get_tf()".
week12_3 = importlib.import_module("Week12-3")

# Import the Week13-1 module in the same working directory as week13_1,
# which contains the get_idf() and get_tf_idf() functions.
week13_1 = importlib.import_module("Week13-1")

# Open the file containing the long positive movie review.
pos_comm_reader = open("sources/movie_review_long_pos.txt", encoding = "utf-8")

# Read the entire positive review and store it as a string.
pos_comm = pos_comm_reader.read()

# Open the file containing the long negative movie review.
neg_comm_reader = open("sources/movie_review_long_neg.txt", encoding = "utf-8")

# Read the entire negative review and store it as a string.
neg_comm = neg_comm_reader.read()

# Print the positive review (currently disabled).
# print(pos_comm)

# Tokenize the positive review and extract its unique content-word lemmas.
pos_tokens = week12_3.tokenizer(pos_comm)

# Tokenize the negative review and extract its unique content-word lemmas.
neg_tokens = week12_3.tokenizer(neg_comm)

# Print the positive review's set of unique tokens (currently disabled).
# print(pos_tokens)

# Calculate the term frequency (TF) of each unique token in the positive review.
pos_tf = week12_3.get_tf(pos_comm, pos_tokens)

# Calculate the term frequency (TF) of each unique token in the negative review.
neg_tf = week12_3.get_tf(neg_comm, neg_tokens)

# Print the positive review's TF dictionary (currently disabled).
# print(pos_tf)

# Create a list containing the positive and negative reviews loaded in this script.
all_docs = [pos_comm, neg_comm]

# Calculate the inverse document frequency (IDF) values for the positive review's tokens.
pos_idf = week13_1.get_idf(pos_tf, all_docs)

# Calculate the inverse document frequency (IDF) values for the negative review's tokens.
neg_idf = week13_1.get_idf(neg_tf, all_docs)

# Print the positive review's IDF dictionary (currently disabled).
# print(pos_idf)

# Calculate the TF-IDF values for the positive review's tokens.
pos_tf_idf = week13_1.get_tf_idf(pos_tf, pos_idf)

# Calculate the TF-IDF values for the negative review's tokens.
neg_tf_idf = week13_1.get_tf_idf(neg_tf, neg_idf)

# Print the positive review's TF-IDF dictionary (currently disabled).
# print(pos_tf_idf)

# Open the file containing the test movie review.
test_comm_reader = open("sources/movie_review_long_test.txt", encoding = "utf-8")

# Read and tokenize the test review, extracting its unique content-word lemmas.
test_tokens = week12_3.tokenizer(test_comm_reader.read())

# Print the test review's set of unique tokens (currently disabled).
# print(test_tokens)

# Define a function to calculate the sum of TF-IDF values for tokens in a new review based on
# positive and negative TF-IDFs.
def sum_tf_idf(new_tokens, tf_idf_dict):

    # Print a message indicating that the calculation is starting (currently disabled).
    # print("ready!")

    # Initialize the total TF-IDF score at zero.
    tf_idf_sum = 0

    # Examine each unique token in the new review.
    for token in new_tokens:

        # Print the current token (currently disabled).
        # print(token)

        # Retrieve the token's TF-IDF value from the dictionary using the get() method.
        # If the token is not found, use 0 as its default value (non-existent = zero frequency).
        # If we just use "tf_idf_dict[token]" as we did, an error occurs if "token" is not
        # found as a key in "tf_idf_dict". This is possible since not all word tokens in
        # the test comment are present in positive/negative comments.
        token_tf_idf = tf_idf_dict.get(token, 0)

        # Print the token's TF-IDF value (currently disabled).
        # print(token_tf_idf)

        # Add the token's TF-IDF value to the running total.
        tf_idf_sum += token_tf_idf

    # Print the final sum of TF-IDF values (currently disabled).
    # print(tf_idf_sum)

    # Return the total TF-IDF score.
    return tf_idf_sum

# Calculate the test review's total TF-IDF score using the positive review's TF-IDF dictionary.
new_vs_pos_sum = sum_tf_idf(test_tokens, pos_tf_idf)

# Calculate the test review's total TF-IDF score using the negative review's TF-IDF dictionary.
new_vs_neg_sum = sum_tf_idf(test_tokens, neg_tf_idf)

# Print the test review's score relative to the positive review.
print(new_vs_pos_sum)

# 0.0383856172557067

# Print the test review's score relative to the negative review.
print(new_vs_neg_sum)

# 0.06531579201430263

# The sum of negative TF-IDFs is higher, so it's likely that the test comment is a negative comment.