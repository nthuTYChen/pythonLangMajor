import importlib

week12_3 = importlib.import_module("Week12-3")
week13_1 = importlib.import_module("Week13-1")

pos_comm_reader = open("sources/movie_review_long_pos.txt", encoding = "utf-8")
pos_comm = pos_comm_reader.read()
neg_comm_reader = open("sources/movie_review_long_neg.txt", encoding = "utf-8")
neg_comm = neg_comm_reader.read()

# print(pos_comm)

pos_tokens = week12_3.tokenizer(pos_comm)
neg_tokens = week12_3.tokenizer(neg_comm)

# print(pos_tokens)

pos_tf = week12_3.get_tf(pos_comm, pos_tokens)
neg_tf = week12_3.get_tf(neg_comm, neg_tokens)

# print(pos_tf)

all_docs = [pos_comm, neg_comm]

pos_idf = week13_1.get_idf(pos_tf, all_docs)
neg_idf = week13_1.get_idf(neg_tf, all_docs)

# print(pos_idf)

pos_tf_idf = week13_1.get_tf_idf(pos_tf, pos_idf)
neg_tf_idf = week13_1.get_tf_idf(neg_tf, neg_idf)

# print(pos_tf_idf)

test_comm_reader = open("sources/movie_review_long_test.txt", encoding = "utf-8")
test_tokens = week12_3.tokenizer(test_comm_reader.read())

# print(test_tokens)

def sum_tf_idf(new_tokens, tf_idf_dict):
    # print("ready!")
    tf_idf_sum = 0
    for token in new_tokens:
        # print(token)
        token_tf_idf = tf_idf_dict.get(token, 0)
        # print(token_tf_idf)
        tf_idf_sum += token_tf_idf
    # print(tf_idf_sum)
    return tf_idf_sum

new_vs_pos_sum = sum_tf_idf(test_tokens, pos_tf_idf)
new_vs_neg_sum = sum_tf_idf(test_tokens, neg_tf_idf)

print(new_vs_pos_sum)
print(new_vs_neg_sum)