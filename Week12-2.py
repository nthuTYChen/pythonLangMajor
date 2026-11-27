import spacy

spacy_en = spacy.load("en_core_web_sm")

pos_adjadv = []
neg_adjadv = []
comp_res = []

def file_loader(filename):
    text_reader = open("sources/" +  filename, encoding = "utf-8")
    return text_reader

def tokenizer(comment):
    comment_processed = spacy_en(comment)
    comment_adjadv = set()
    for token in comment_processed:
        if token.pos_ == "ADJ" or token.pos_ == "ADV":
            comment_adjadv.add(token.lemma_)
    return comment_adjadv

def add_tokens(comment, comment_type):
    comment_adjadv_set = tokenizer(comment)
    if comment_type == "pos":
        pos_adjadv.extend(list(comment_adjadv_set))
    else:
        neg_adjadv.extend(list(comment_adjadv_set))

def comp_comm(comment):
    comment_adjadv_set = tokenizer(comment)
    found_pos_adjadv = set.intersection(comment_adjadv_set, pos_adjadv_final)
    found_neg_adjadv = set.intersection(comment_adjadv_set, neg_adjadv_final)
    # print(str(len(found_pos_adjadv)) + " / " + str(len(found_neg_adjadv)))
    if len(found_pos_adjadv) > len(found_neg_adjadv):
        # print("pos")
        comp_res.append("pos")
    elif len(found_neg_adjadv) > len(found_pos_adjadv):
        # print("neg")
        comp_res.append("neg")
    else:
        #print("neut")
        comp_res.append("neut")

pos_comm = file_loader("movie_comments_pos_training.txt")

#pos_comm_sample_tokens = add_tokens(pos_comm.readline(), "pos")

for comment in pos_comm:
    add_tokens(comment, "pos")

# print(sorted(pos_adjadv))

neg_comm = file_loader("movie_comments_neg_training.txt")

for comment in neg_comm:
    add_tokens(comment, "neg")

# print(sorted(neg_adjadv))

pos_adjadv_set = set(pos_adjadv)
neg_adjadv_set = set(neg_adjadv)
common_adjadv = set.intersection(pos_adjadv_set, neg_adjadv_set)

# print(sorted(common_adjadv))

pos_adjadv_final = pos_adjadv_set - common_adjadv
neg_adjadv_final = neg_adjadv_set - common_adjadv

# print(sorted(pos_adjadv_final))
# print(sorted(neg_adjadv_final))

# test_comm = file_loader("movie_comments_test.txt")
test_comm = file_loader("rotten_tomatoes_test_comments.txt")

for comment in test_comm:
    comp_comm(comment)

# print(comp_res)

correct_n = 0

for index in range(0, 320):
    # print(index)
    if index < 160 and comp_res[index] == "pos":
        correct_n += 1
    elif index >= 160 and comp_res[index] == "neg":
        correct_n += 1

print(correct_n / 320)