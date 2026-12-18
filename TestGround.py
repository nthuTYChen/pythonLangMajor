import spacy
rt_training = open("sources/rotten_tomatoes_training_comments.txt", encoding = "utf-8")
rt_training_labels = open("sources/rotten_tomatoes_training_labels.txt", encoding = "utf-8")
# Declare an empty set for storing all unique word tokens and their counts
bag_of_words = set()
# Load the English language model first
spacy_en = spacy.load("en_core_web_sm")

def line_process(comment):
	# Iterate through all training comments
	# A list for storing the tokens of "clean" comments
	comment_token_clean = []
	# Tokenize a comment after stripping off redundant spacings
	comment_tokens = spacy_en(comment.strip())
	# Iterate through tokens
	for token in comment_tokens:
		# Include a token only if it is NOT a punctuation mark,
		# a symbol, or a stop word.
		if not (token.pos_ == "PUNCT" or token.pos_ == "SYM" or token.is_stop):
			# Add the token's lemma to the clean comment with a space
			comment_token_clean.append(token.lemma_)
	# After all the tokens are processed, return the list of "clean" tokens
	return comment_token_clean

all_processed_training = []
for comment in rt_training:
	# Send each training comment to line_process() and assign the result
	# (i.e., a clean set of word tokens) to training_tokens.
	training_tokens = line_process(comment)
	# Append each token list to the master list of processed comments
	all_processed_training.append(training_tokens)
	# Update the bag of words with each list of comments
	bag_of_words.update(training_tokens)
# Just the first five processed comments
print(all_processed_training[:5])
print(sorted(bag_of_words))

# Convert the unordered set of a bag of words into an ordered list, so that coding
# can follow exactly the same order of word tokens in the bag.
bag_of_words_list = sorted(bag_of_words)
# The function receives a list of tokenized comments
def encode_bag_of_words(comments_list):
	# An empty list for storing lists of bag-of-words encoding for each comment
	comments_encoded = []
	# Iterate through the comment list
	for comment in comments_list:
		# An empty list for storing the encoding of each word in the bag
		# for the current comment
		current_comment_codes = []
		# Iterate through the ordered bag of words
		for word in bag_of_words_list:
			# Count the number of the word token in the tokenized comment
			# (as a list) using the count() method. Then, append the count
			# to the current coding list:
			current_comment_codes.append(comment.count(word))
		# After processing a comment, append the current list of coding
		# to the master list
		comments_encoded.append(current_comment_codes)
	# At the end, return the master list
	return comments_encoded
# Test the encoding function by sending the entire processed comment list
rt_training_coding = encode_bag_of_words(all_processed_training)
# Get the coding of the first comment in the list
print(rt_training_coding[0])

def label_process(labels):
	# Declare an empty list for processed labels
	labels_clean = []
	# Iterate through the read labels
	for label in labels:
		# Strip of redundant spacings and line breaks
		label_clean = label.strip()
		# Skip empty lines
		if not label_clean == "":
			# The int() function coverts digit characters into integers
			labels_clean.append(int(label_clean))
	# Return the processed labels
	return labels_clean

# Process training comment labels
rt_training_labels_clean = label_process(rt_training_labels)
from sklearn.linear_model import LogisticRegression
# max_iter controls the number of training cycles; 100 is a reasonable number
# random_state controls the algorithm of random sampling; setting this number
# guarantees that we obtain the same model
comment_model = LogisticRegression(max_iter=100,
                                   random_state=42).fit(rt_training_coding, rt_training_labels_clean)

# Load the test comments/labels
rt_test = open("sources/rotten_tomatoes_test_comments.txt", encoding = "utf-8")
rt_test_labels = open("sources/rotten_tomatoes_test_labels.txt", encoding = "utf-8")

# Create an empty list for storing all processed test comments
all_processed_test = []
# Iterate through test comments, send each test comment to the line_processing
# function, and append the list of word tokens to the master list
for comment in rt_test:
	test_tokens = line_process(comment)
	all_processed_test.append(test_tokens)
# Get the bag-of-words coding of each test comments
rt_test_coding = encode_bag_of_words(all_processed_test)
# Process test comment labels
rt_test_labels_clean = label_process(rt_test_labels)

predict_res = comment_model.predict(rt_test_coding)
# The output of predict() is a "numpy" array, so convert it back to the regular
# list using the "numpy.ndarray.tolist" function
predict_res_list = predict_res.tolist()
# Check the first five predicted values
print(predict_res_list[:5])

# Zip the predicted and actual values lists into a list of tuples
predicted_vs_actual = zip(predict_res_list, rt_test_labels_clean)
# The count of correct predictions
correct_n = 0
# Iterate through the tuple list for making comparisons
for predicted, actual in predicted_vs_actual:
	# Increase the count by 1 if the predicted value is identical to the actual
	# value.
	if predicted == actual:
		correct_n += 1
# Calculate the accuracy rate: The number of correct predictions divided by the
# number of comparisons.
print(correct_n / len(predict_res_list))
