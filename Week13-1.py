import importlib, math

week12_3 = importlib.import_module("Week12-3")

# print(week12_3.pos_comm)

def get_idf(tf_dict, doc_list):
    # print(doc_list[0])
    idf_dict = {}
    tokenized_docs = []
    for doc in doc_list:
        # print(doc)
        doc_processed = week12_3.spacy_en(doc)
        tokenized_docs.append(doc_processed)
    for word in tf_dict:
        # print(word)
        doc_count = 0
        for tokenized_doc in tokenized_docs:
            for token in tokenized_doc:
                if word == token.lemma_:
                    # print("yes")
                    doc_count += 1
                    break
        idf_dict[word] = len(doc_list) / doc_count
    return idf_dict

all_docs = [week12_3.pos_comm, week12_3.neg_comm]
pos_idf = get_idf(week12_3.pos_tf, all_docs)
neg_idf = get_idf(week12_3.neg_tf, all_docs)

# print(pos_idf)
# print(neg_idf)

def get_tf_idf(tf_dict, idf_dict):
    # print("ready!")
    tf_idf_dict = {}
    for word, word_tf in tf_dict.items():
        # print(word)
        # print(word_tf)
        word_idf = idf_dict[word]
        # print(word_idf)
        tf_idf_dict[word] = word_tf * math.log(word_idf)
    # print(tf_idf_dict)
    return tf_idf_dict

pos_tf_idf = get_tf_idf(week12_3.pos_tf, pos_idf)
neg_tf_idf = get_tf_idf(week12_3.neg_tf, neg_idf)

# print(pos_tf_idf)
# print(neg_tf_idf)