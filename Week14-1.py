import spacy

rt_training = open("sources/rotten_tomatoes_training_comments.txt", encoding = "utf-8")
rt_training_labels = open("sources/rotten_tomatoes_training_labels.txt", encoding = "utf-8")

bag_of_words = set()

spacy_en = spacy.load("en_core_web_sm")

def line_process(comment):
    comment_token_clean = []
    comment_tokens = spacy_en(comment.strip())
    for token in comment_tokens:
        if not (token.pos_ == "PUNCT" or token.pos_ == "SYM" or token.is_stop):
            comment_token_clean.append(token.lemma_)
        # print(token.lemma_)
    # print(comment_token_clean)
    return comment_token_clean

all_processed_training = []

for comment in rt_training:
    training_tokens = line_process(comment)
    all_processed_training.append(training_tokens)
    bag_of_words.update(training_tokens)

# print(all_processed_training[:5])
# print(sorted(bag_of_words))

bag_of_words_list = sorted(bag_of_words)

def encode_bag_of_words(comments_list):
    comments_encoded = []
    for li in comments_list:
        current_comment_code = []
        for word in bag_of_words_list:
            # print(li.count(word))
            word_count = li.count(word)
            current_comment_code.append(word_count)
        # print(current_comment_code)
        comments_encoded.append(current_comment_code)
    return comments_encoded

rt_training_code = encode_bag_of_words(all_processed_training)

rt_training_labels_text = rt_training_labels.read()
rt_training_labels_lines = rt_training_labels_text.split("\n")

#print(rt_training_labels_lines[:5])

rt_training_labels_processed = []

for label in rt_training_labels_lines:
    label_num = int(label)
    rt_training_labels_processed.append(label_num)

# print(rt_training_labels_processed[:5])

from sklearn.linear_model import LogisticRegression

comment_model = LogisticRegression(max_iter = 100, random_state = 42).fit(rt_training_code, rt_training_labels_processed)

rt_test = open("sources/rotten_tomatoes_test_comments.txt", encoding = "utf-8")
rt_test_labels = open("sources/rotten_tomatoes_test_labels.txt", encoding = "utf-8")

all_processed_test = []

for comment in rt_test:
    test_tokens = line_process(comment)
    all_processed_test.append(test_tokens)

# print(all_processed_test[0])

rt_test_code = encode_bag_of_words(all_processed_test)

# print(rt_test_code[0])

rt_test_labels_text = rt_test_labels.read()
rt_test_labels_lines = rt_test_labels_text.split("\n")

rt_test_labels_processed = []

for label in rt_test_labels_lines:
    label_num = int(label)
    rt_test_labels_processed.append(label_num)

# print(rt_test_labels_processed[:5])

predict_res = comment_model.predict(rt_test_code)
predict_res_list = predict_res.tolist()

# print(predict_res_list[:5])

predict_vs_actual = zip(predict_res_list, rt_test_labels_processed)

correct_n = 0

for predicted, actual in predict_vs_actual:
    # print(predicted == actual)
    if predicted == actual:
        correct_n += 1

acc_prob = correct_n / len(predict_res_list)

# print(acc_prob)