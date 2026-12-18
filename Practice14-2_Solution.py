# A positive movie review
pos_comm = "This thriller is tense, gripping, and consistently engaging, with clever twists and strong performances that keep the suspense high. The final reveal is genuinely satisfying, leaving you with that rare feeling of having watched something smart, thrilling, and carefully crafted."
# A negative movie review
neg_comm = "This thriller starts with promise but quickly becomes boring and predictable. The suspense feels weak and repetitive, the characters are flat, and the final twist is so disappointing that it makes the entire messy story feel like a complete waste."

# Do not change anything above

# Complete the following tasks

# (1) Import the spaCy package and the English model (LARGE web core) as "spacy_en".
import spacy
spacy_en = spacy.load("en_core_web_lg")

# (2) Create a baseline model "spacy_pos_base" by loading the words "positive" into "spacy_en".
spacy_pos_base = spacy_en("positive")

# (3) Tokenize the two comments using "spacy_en" as "spacy_pos" and "spacy_neg".
spacy_pos = spacy_en(pos_comm)
spacy_neg = spacy_en(neg_comm)

# (4) Create a similarity sum "pos_sim_sum" (default = 0) for the comparison between the word "positive"
#     and every adjective and adverb in "spacy_pos" (see below).
pos_sim_sum = 0

# (5) Iterate "spacy_pos" and retrieve each word token in a for loop.
for token in spacy_pos:

    # (5a) In the for loop, check if the POS of the current token is "ADJ" or "ADV". If so, load the lemma
    #      of the token into "spacy_en" and assign the output to "spacy_adj_adv".
    if token.pos_ == "ADJ" or token.pos_ == "ADV":
        spacy_adj_adv = spacy_en(token.lemma_)

        # (5b) Then, get the similarity between "spacy_pos_base" and "spacy_adj_adv" using similarity(),
        # and add the similarity score to "pos_sim_sum".
        pos_sim_sum += spacy_adj_adv.similarity(spacy_pos_base)

# (6) Repeat (4) to (5b) for the comparison between the word "positive" and all adjectives and adverbs
#     in "spacy_neg". Change the name of the variables wherever appropriate so the variable names
#     are specifically for this comparison.

neg_sim_sum = 0

for token in spacy_neg:
    if token.pos_ == "ADJ" or token.pos_ == "ADV":
        spacy_adj_adv = spacy_en(token.lemma_)
        neg_sim_sum += spacy_adj_adv.similarity(spacy_pos_base)

# (7) Check if the similarity sum in "pos_sim_sum" is indeed higher, which suggests that "pos_comm"
#     is indeed MORE positive. You can simply print the two sums.

print(pos_sim_sum)
print(neg_sim_sum)
print(pos_sim_sum > neg_sim_sum) # True