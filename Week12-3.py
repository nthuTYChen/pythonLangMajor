import math, spacy

pos_comm = "This thriller is tense, gripping, and consistently engaging, with clever twists and strong performances that keep the suspense high. The final reveal is genuinely satisfying, leaving you with that rare feeling of having watched something smart, thrilling, and carefully crafted."
neg_comm = "This thriller starts with promise but quickly becomes boring and predictable. The suspense feels weak and repetitive, the characters are flat, and the final twist is so disappointing that it makes the entire messy story feel like a complete waste."

spacy_en = spacy.load("en_core_web_sm")

def tokenizer(text):
    text_processed = spacy_en(text)
    all_tokens = []
    for token in text_processed:
        if not(token.pos_ == "PUNCT" or token.pos_ == "SYM" or token.is_stop):
            all_tokens.append(token.lemma_)
    return set(all_tokens)

def get_tf(doc, uniq_token):
    tf_dict = {}
    doc_processed = spacy_en(doc)
    for target_token in uniq_token:
        count = 0
        length_count = 0
        for token in doc_processed:
            length_count += 1
            if target_token == token.lemma_:
                count += 1
        # print(target_token + " / " + str(count))
        tf_dict[target_token] = count / length_count
    return tf_dict

pos_tokens = tokenizer(pos_comm)
# print(sorted(pos_tokens))
pos_tf = get_tf(pos_comm, pos_tokens)
neg_tokens = tokenizer(neg_comm)
neg_tf = get_tf(neg_comm, neg_tokens)

print(pos_tf)
print(neg_tf)