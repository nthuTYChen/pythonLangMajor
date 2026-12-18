new_test_comments = [
    "This film is absolutely brilliant, featuring outstanding performances, clever dialogue, and a compelling storyline that keeps audiences thoroughly entertained.",
    "A remarkably engaging and beautifully crafted movie, with excellent pacing, memorable characters, and genuinely impressive cinematography throughout its runtime.",
    "This movie is disappointingly dull, with predictable plot twists, awkward dialogue, and poorly developed characters that make the story tedious.",
    "Despite its promising premise, the film quickly becomes boring, featuring uninspired performances, confusing storytelling, and painfully repetitive scenes throughout.",
    "An incredibly frustrating and poorly executed production, with ridiculous dialogue, weak characterization, and an unnecessarily complicated plot that never becomes interesting."
]

# Among the above five new test comments, the first two are positive, and the last three are negative.
# Do not change anything above

# Complete the follow tasks in this script.

# (1) Import the "importlib" package, and then import the Week14-1 demo in the same working directory
# as "week14_1", so you can have access to all the functions in Week14_1.

import importlib
week14_1 = importlib.import_module("Week14_1")

# (2) Create an empty list "processed_test_comments" for storing each tokenized new test comment.

processed_test_comments = []

# (3) In a for loop, iterate through "new_test_comment".

# (3a) In the for loop send each comment in "new_test_comment" to line_process() in Week14-1, and append
# each tokenized comment returned from line_process() to the master list "processed_test_comments".
# After this for loop, you can try to print out the first item in "processed_test_comments", and you should
# see a list of word tokens in the output. This printing statement is not required in your submission.

for comment in new_test_comments:
    processed_comment_tokens = week14_1.line_process(comment)
    processed_test_comments.append(processed_comment_tokens)

# (4) Outside the for loop in (3), send the entire master list to encode_bag_of_words() in Week14-1, and
# assign the returned bag-of-words coding to "new_test_coding". Again, you can try to print out the first
# list in "new_test_coding", and you should see a list of numbers, which represent the number of tokens
# of each word in the "bag" found in a test comment.

new_test_coding = week14_1.encode_bag_of_words(processed_test_comments)

# (5) Send the coding list "new_test_coding" to "comment_model" in Week14-1 and get the predictions using
# the predict() function of the model. Assign the returned list of predictions to "new_test_predictions".

new_test_predictions = week14_1.comment_model.predict(new_test_coding)

# (6) "new_test_predictions" is a "numpy" list, so we need to convert it to a regular list using the
# tolist() method. Assign the converted list to "new_test_predictions_list".

new_test_prediction_list = new_test_predictions.tolist()

# (7) Print the list of predicted values (0 = negative and 1 = positive). You can check the number of
# matches yourself (it should be a 100% accuracy rate). There's no need to calculate it in this script.

print(new_test_prediction_list)