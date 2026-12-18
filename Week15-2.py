# Overall flow:
# 1. Load the trigram frequency data from a JSON file.
# 2. Define a function to randomly select a trigram based on its frequency.
# 3. Define a function to generate a comment using a probabilistic trigram model.
# 4. Start with a trigram beginning with "^" and repeatedly select the next trigram.
# 5. Stop when no matching subsequent trigram can be found.
# 6. Generate and print ten comments.

# Import json for loading the trigram data and random for random selection.
import json, random

# Open the JSON file containing the trigram frequency data.
trigram_file = open("sources/rotten_tomatoes_trigram.json", encoding = "utf-8")
# Load the JSON data and convert it into a Python list of dictionaries.
all_trigrams = json.load(trigram_file)
# Close the input file.
trigram_file.close()

# Print the first five trigrams and their frequencies.
print(all_trigrams[:5])

# Define a function to randomly select a trigram based on its relative frequency.
def random_select(trigrams):
    # Initialize the sum of the frequencies of the candidate trigrams.
    freq_sum = 0
    # Iterate through the candidate trigrams.
    for trigram in trigrams:
        # Add the current trigram's frequency to the total frequency.
        freq_sum += trigram["freq"]
    # Iterate through the candidate trigrams again.
    for trigram in trigrams:
        # Calculate the probability of selecting the current trigram.
        trigram["prob"] = trigram["freq"] / freq_sum
    # Generate a random floating-point number between 0 (inclusive) and 1 (exclusive).
    rand_prob = random.random()
    # Initialize the accumulated probability.
    acc_prob = 0
    # Iterate through the candidate trigrams.
    for trigram in trigrams:
        # Add the current trigram's probability to the accumulated probability.
        acc_prob += trigram["prob"]
        # Check whether the accumulated probability exceeds the randomly generated number.
        if acc_prob > rand_prob:
            # Return the selected trigram.
            return trigram

# Optional: Randomly select one trigram from the first five trigrams and display it.
# selected_trigram = random_select(all_trigrams[:5])
# print(selected_trigram)

# Define a function to generate a comment using the trigram model.
def assemble_comment():
    # Initialize an empty list to store trigrams that begin with "^".
    first_trigrams = []
    # Iterate through all available trigrams.
    for trigram in all_trigrams:
        # Check whether the first token of the trigram is the beginning marker.
        if trigram["n_1"] == "^":
            # Add the matching trigram to the list of possible starting trigrams.
            first_trigrams.append(trigram)
    # Randomly select a starting trigram based on its relative frequency.
    selected_trigram = random_select(first_trigrams)
    # Initialize the generated comment with the three tokens of the selected trigram.
    final_comment = [selected_trigram["n_1"], selected_trigram["n_2"], selected_trigram["n_3"]]
    # Optional: Display the selected starting trigram.
    # print(selected_trigram)
    # Set the control variable to True to begin generating the comment.
    continue_assemble = True
    # Continue generating the comment as long as the control variable is True.
    while continue_assemble:
        # Set the first token of the next trigram to the second token of the current trigram.
        new_n_1 = selected_trigram["n_2"]
        # Set the second token of the next trigram to the third token of the current trigram.
        new_n_2 = selected_trigram["n_3"]
        # Initialize an empty list to store matching subsequent trigrams.
        next_trigrams = []
        # Iterate through all available trigrams.
        for trigram in all_trigrams:
            # Check whether the first two tokens match the last two tokens of the current trigram.
            if trigram["n_1"] == new_n_1 and trigram["n_2"] == new_n_2:
                # Add the matching trigram to the list of possible next trigrams.
                next_trigrams.append(trigram)
        # Check whether any matching subsequent trigrams were found.
        if len(next_trigrams) == 0:
            # Stop generating the comment if no matching possible next trigram exists.
            continue_assemble = False
        # If matching subsequent trigrams are available:
        else:
            # Randomly select the next trigram based on its relative frequency.
            selected_trigram = random_select(next_trigrams)
            # Append the third token of the selected trigram to the generated comment.
            final_comment.append(selected_trigram["n_3"])
    # Join all generated tokens into a single string, separated by spaces.
    final_comment_str = " ".join(final_comment)
    # Print the generated comment.
    print(final_comment_str)

# Generate and print ten comments using the trigram model.
for cycle in range(0, 10):
    # Generate one comment in the current iteration.
    assemble_comment()
