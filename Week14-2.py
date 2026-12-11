import spacy  # Import spaCy for natural language processing and word-vector similarity calculations.

# Load spaCy's small English language model.
# If you have "en_core_web_lg" installed (the LARGE model), you can get more accurate similarity scores
# with the model.
spacy_en = spacy.load("en_core_web_sm")

# Store a sample sentence for semantic analysis.
sample_text = "I am living a happy life, although I have been dealing with different challenges."

# Process the word "emotion" and create a spaCy Doc object.
# This object will serve as the reference for the similarity comparisons.
emotion_model = spacy_en("emotion")

# Process the sample sentence using the spaCy language model.
sample_text_model = spacy_en(sample_text)

# Extract and examine each noun phrase (noun chunk) in the sample sentence.
for chunk in sample_text_model.noun_chunks:

    # Calculate the semantic similarity between the noun phrase and "emotion".
    sim_score = chunk.similarity(emotion_model)

    # Print the noun phrase and its similarity score.
    print(chunk.text + ":" + str(sim_score))

    # Print only the noun phrase (currently disabled).
    # print(chunk.text)

# Process the word "happy" and create a spaCy Doc object.
happy_model = spacy_en("happy")

# Process the word "positive" and create a spaCy Doc object.
positive_model = spacy_en("positive")

# Calculate and print the semantic similarity between "happy" and "positive".
print(happy_model.similarity(positive_model))