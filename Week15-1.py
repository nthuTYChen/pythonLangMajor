# Overall flow:
# 1. Load spaCy and the JSON module.
# 2. Read and tokenize the Rotten Tomatoes training comments.
# 3. Add beginning ("^") and ending ("$") markers to each comment.
# 4. Extract all consecutive three-token sequences (trigrams).
# 5. Count the frequency of each unique trigram.
# 6. Save the trigram data in a JSON file.

# Import spaCy for NLP processing and json for saving data.
import spacy, json

# Load the English spaCy language model.
spacy_en = spacy.load("en_core_web_sm")

# Open the training comments file for reading.
training_comm = open("sources/rotten_tomatoes_training_comments.txt", encoding = "utf-8")

# Initialize an empty list to store the tokenized comments.
processed_comm = []

# Iterate through each comment in the training file.
for comment in training_comm:
    # Remove leading and trailing whitespace and newline characters.
    comment_clean = comment.strip()
    # Process the comment with spaCy and tokenize it.
    tokens = spacy_en(comment)
    # Initialize the token list with "^" as the beginning-of-comment marker.
    comment_token_list = ["^"]
    # Iterate through each token produced by spaCy.
    for token in tokens:
        # Append the token's original text to the list.
        comment_token_list.append(token.text)
    # Add "$" as the end-of-comment marker.
    comment_token_list.append("$")
    # Append the completed token list to processed_comm.
    processed_comm.append(comment_token_list)

# Initialize an empty list to store unique trigrams and their frequencies.
all_trigrams = []

# The process below can be slow. Be patient and let it run.

# Iterate through each tokenized comment.
for comment in processed_comm:
    # Iterate through positions where a complete three-token sequence is available.
    for index in range(0, len(comment) - 2):
        # Retrieve the first token of the current trigram.
        n_1 = comment[index]
        # Retrieve the second token of the current trigram.
        n_2 = comment[index + 1]
        # Retrieve the third token of the current trigram.
        n_3 = comment[index + 2]
        # Optional: Print the current trigram for inspection.
        # print(n_1 + " " + n_2 + " " + n_3)
        # Check whether any trigram has been recorded yet. If there's no trigram
        # in this master list, the length will be zero. In this case, just add
        # the first trigram to the master list. See below for why this step is necessary.
        if(len(all_trigrams) == 0):
            # Create the first trigram dictionary with an initial frequency of 1.
            new_trigram = {"n_1": n_1, "n_2": n_2, "n_3": n_3, "freq": 1}
            # Add the first trigram to the list.
            all_trigrams.append(new_trigram)
        # If at least one trigram has already been recorded:
        else:
            # Iterate through all previously recorded unique trigrams. If the master list
            # "all_trigram", this loop does not run because there's nothing to iterate through.
            # That's why the first trigram has to be added first in order to make this following
            # for loop work.
            for index in range(0, len(all_trigrams)):
                # Retrieve the current trigram dictionary.
                trigram = all_trigrams[index]
                # Check whether all three tokens match the current trigram.
                if trigram["n_1"] == n_1 and trigram["n_2"] == n_2 and trigram["n_3"] == n_3:
                    # Increase the frequency of the matching trigram by 1.
                    trigram["freq"] += 1
                    # Stop searching because the matching existing trigram has been found.
                    break
                # Check whether the current dictionary is the last one and no match has been found,
                # which, if True, implies that we have found a new trigram that has not been added
                # to the master list.
                elif index == len(all_trigrams) - 1:
                    # Create a new trigram dictionary with an initial frequency of 1.
                    new_trigram = {"n_1": n_1, "n_2": n_2, "n_3": n_3, "freq": 1}
                    # Append the new unique trigram to the list.
                    all_trigrams.append(new_trigram)

# Print the first five unique trigrams and their frequencies.
print(all_trigrams[:5])
# Print the total number of unique trigrams.
print(len(all_trigrams))

# Open the output JSON file in write mode (create or overwrite).
trigram_file = open("sources/rotten_tomatoes_trigram.json", "w", encoding = "utf-8")
# Serialize the trigram list into JSON format and write it to the file.
json.dump(all_trigrams, trigram_file)
# Close the output file.
trigram_file.close()
