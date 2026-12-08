import spacy, math

sample_comms = [
    "Excellent work! Your content is very clear, well-organized, and thoughtfully presented. You explain your ideas effectively and demonstrate a very good understanding of the topic.",
    "Great job! Your work is very informative, carefully structured, and nicely presented. You communicate your ideas clearly and provide relevant details to support your discussion.",
    "Well done! Your presentation is clear, engaging, and thoughtfully organized. You demonstrate a good understanding of the topic and express your ideas in a very effective way."
]

# Do not change anything above. Complete the assigned tasks by adding new code below.

# (1)
spacy_en = spacy.load("en_core_web_sm")

# (2)
comm_words = set()

# (3a)
for comm in sample_comms:
    # (3b)
    comm_processed = spacy_en(comm)
    # (3c.a)
    for token in comm_processed:
        # (3c.b)
        if token.pos_ != "PUNCT" and token.pos_ != "SYM" and token.is_stop == False:
            comm_words.add(token.lemma_)

# (4)
comm_words_sorted_list = sorted(comm_words)

print(comm_words_sorted_list)

# 80 points (out of 100) can be awarded if everything up to this point is done correctly.

# (5a)
# Get every word from the unique word type list
for comm_word in comm_words_sorted_list:
    # (5b)
    # Initiate a counter that begins with zero for each word type
    doc_count = 0
    # (5c.a)
    # Get every comment out of the comment list
    for comm in sample_comms:
        # (5c.b)
        # Convert each sample comment into lowercase first before making the comparison
        if comm_word in comm.lower():
            # If a word type is found in a lower-case comment, the counter increases by 1
            doc_count += 1
    # (5d)
    # When the comparison between a word type and all the documents ends, calculated ln(idf)
    # The number of documents (3) divided by the number of documents that includes the
    # current word type, followed by log-transformation
    log_idf = math.log(len(sample_comms) / doc_count)
    # Print out each ln(idf)
    print(log_idf)