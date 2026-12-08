# Below are two lists of frequency counts. In the first list, each value represents the number of a word
# token included in a document with a length of 30 tokens. In the second list, each value represents the number of
# a word type found in 5 different documents.

# Imagine that these frequency counts are for the five different word tokens, such as "sweet", "music", "outstanding",
# "feel", and "of".
freq_within_doc = [3, 1, 2, 1, 5]
freq_across_doc = [1, 3, 1, 4, 4]

# 0. While I did not explicitly mention this in the instruction, you should import the "math" package
# so you can use the log function.
import math

# 1. Zip the two lists together as a tuple list "freq_count".
freq_count = zip(freq_within_doc, freq_across_doc)

# 2. Iterate through "freq_count" in a for loop. For each pair of frequency counts in "freq_count", calculate and
# print tf-idf.
for freq_w_doc, freq_a_doc in freq_count:
    # The term frequency in a document is the frequency of a word token in the document
    # divided by the length of the document.
    tf = freq_w_doc / 30
    # The inverse document frequency is the total number of documents divided by the number of documents including
    # the current word token.
    idf = 5 / freq_a_doc
    print(tf * math.log(idf))

# The output should be:
# 0.16094379124341004
# 0.017027520792199692
# 0.10729586082894002
# 0.0074381183771403256
# 0.037190591885701625