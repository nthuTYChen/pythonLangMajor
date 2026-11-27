# (1)
import spacy
spacy_en = spacy.load("en_core_web_sm")
# (2)
pos_comm_reader = open("sources/movie_comments_pos_training.txt", encoding = "utf-8")
# (3)
pos_adjs = set()
# (4)
def search_adj(comment):
    # (4a)
    comment_tokens = spacy_en(comment)
    # (4b)
    for token in comment_tokens:
        # (4c)
        if token.pos_ == "ADJ":
            # (4d)
            pos_adjs.add(token.lemma_)

# (5)
for line in pos_comm_reader:
    search_adj(line)

# (6)
print(sorted(pos_adjs))
pos_comm_reader.close()