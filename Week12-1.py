import spacy

spacy_en = spacy.load("en_core_web_sm")

sample_str = "Mary likes John because of his good personality."

sample_str_processed = spacy_en(sample_str)

for token in sample_str_processed:
    print(token.text + " / " + token.pos_ + " / " + token.lemma_ + " / " + str(token.is_stop))

for token in sample_str_processed:
    if token.pos_ == "ADJ":
        print(token.text)