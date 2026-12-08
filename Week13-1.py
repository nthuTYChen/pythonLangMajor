# Import importlib for loading another Python module and math for logarithmic calculations.
import importlib, math

# Import the Week12-3 module in the same working directory as week12_3,
# which contains the spaCy model, reviews, and TF dictionaries
# built based on tokenized positive and negative comments.
# All these elements can be accessed via "week12_3.x", where "x" is the name of an object in "week12_3".
week12_3 = importlib.import_module("Week12-3")

# Print the positive review stored in Week12-3 (currently disabled).
# print(week12_3.pos_comm)

# Define a function to calculate the inverse document frequency (IDF) of each word,
# based on a TF dictionary and a list of documents
def get_idf(tf_dict, doc_list):

    # Print the first document in the document list (currently disabled).
    # print(doc_list[0])

    # Create an empty dictionary to store the IDF values for each word token in the
    # TF dictionary.
    idf_dict = {}

    # Create an empty list to store the spaCy-processed documents from the document list.
    tokenized_docs = []

    # Process each document in the document list.
    for doc in doc_list:

        # Print the current document (currently disabled).
        # print(doc)

        # Tokenize the document using the English spaCy model imported from Week12-3 (spacy_en).
        doc_processed = week12_3.spacy_en(doc)

        # Append the processed document (Doc object) to the end of the list of tokenized documents.
        tokenized_docs.append(doc_processed)

    # Calculate the IDF value for each word in the TF dictionary.
    for word in tf_dict:

        # Print the current word (currently disabled).
        # print(word)

        # Initialize the number of documents containing this word.
        doc_count = 0

        # Examine each processed document.
        for tokenized_doc in tokenized_docs:

            # Examine each token in the current document.
            for token in tokenized_doc:

                # Check whether the current token's lemma matches the target word.
                if word == token.lemma_:

                    # Print a confirmation message (currently disabled).
                    # print("yes")

                    # Increase the document count when the word is found.
                    doc_count += 1

                    # Stop searching this document to avoid counting the same word more than once.
                    break

        # Calculate IDF as the total number of documents divided by the number containing the word.
        idf_dict[word] = len(doc_list) / doc_count

    # Return the dictionary containing the IDF values.
    return idf_dict

# Create a list containing the positive and negative reviews retrieved from week12_3.
all_docs = [week12_3.pos_comm, week12_3.neg_comm]

# Calculate IDF values for the words in the positive review's TF dictionary retrieved from week12_3.
pos_idf = get_idf(week12_3.pos_tf, all_docs)

# Calculate IDF values for the words in the negative review's TF dictionary.
neg_idf = get_idf(week12_3.neg_tf, all_docs)

# Print the positive review's IDF dictionary (currently disabled).
# print(pos_idf)

# Print the negative review's IDF dictionary (currently disabled).
# print(neg_idf)

# Define a function to calculate TF-IDF values using TF and IDF dictionaries.
def get_tf_idf(tf_dict, idf_dict):

    # Print a message indicating that the calculation is starting (currently disabled).
    # print("ready!")

    # Create an empty dictionary to store the TF-IDF values.
    tf_idf_dict = {}

    # Retrieve each word and its TF value from the TF dictionary.
    for word, word_tf in tf_dict.items():

        # Print the current word (currently disabled).
        # print(word)

        # Print the word's TF value (currently disabled).
        # print(word_tf)

        # Retrieve the IDF value corresponding to the current word.
        word_idf = idf_dict[word]

        # Print the word's IDF value (currently disabled).
        # print(word_idf)

        # Calculate TF-IDF by multiplying TF by the natural logarithm of IDF.
        tf_idf_dict[word] = word_tf * math.log(word_idf)

    # Print the completed TF-IDF dictionary (currently disabled).
    # print(tf_idf_dict)

    # Return the dictionary containing the TF-IDF values.
    return tf_idf_dict

# Calculate TF-IDF values for the positive review.
pos_tf_idf = get_tf_idf(week12_3.pos_tf, pos_idf)

# Calculate TF-IDF values for the negative review.
neg_tf_idf = get_tf_idf(week12_3.neg_tf, neg_idf)

# Print the positive review's TF-IDF dictionary (currently disabled).
# print(pos_tf_idf)

# Print the negative review's TF-IDF dictionary (currently disabled).
# print(neg_tf_idf)