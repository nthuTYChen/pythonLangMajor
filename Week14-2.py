import spacy

spacy_en = spacy.load("en_core_web_sm")

sample_text = "I am living a happy life, although I have been dealing with different challenges."

emotion_model = spacy_en("emotion")

sample_text_model = spacy_en(sample_text)

for chunk in sample_text_model.noun_chunks:
    sim_score = chunk.similarity(emotion_model)
    print(chunk.text + ":" + str(sim_score))
    # print(chunk.text)

happy_model = spacy_en("happy")
positive_model = spacy_en("positive")

print(happy_model.similarity(positive_model))


