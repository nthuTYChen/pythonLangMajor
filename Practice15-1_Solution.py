sample_comm = "This thriller is tense , gripping , and consistently engaging , with clever twists and strong performances that keep the suspense high . The final reveal is genuinely satisfying , leaving you with that rare feeling of having watched something smart , thrilling , and carefully crafted ."

# Do not change anything above.

# Complete the tasks below.

# (1) Split "sample_comm" by a single space character to tokenize the string into a list "sample_comm_tokens".
sample_comm_tokens = sample_comm.split(" ")

# (2) Create an empty list called "comm_bigrams".
comm_bigrams = []

# (3) Create a for loop, which iterate through a range from 0 to the length of "sample_comm_tokens" minus 1.
#     In each iteration, the number taken from the range is assigned to the local variable called "index".
for index in range(0, len(sample_comm_tokens) - 1):

    # (3a) Based on the current index number, take a token and its next token from "sample_comm", which are assigned to
    #      "current_token" and "next_token" respectively.
    current_token = sample_comm_tokens[index]
    next_token = sample_comm_tokens[index + 1]

    # (3b) Combine "current_token" and "next_token" with a single space character in between, and assign the output
    #      to "current_bigram".
    current_bigram = current_token + " " + next_token

    # (3c) Append "current_bigram" to "comm_bigrams".
    comm_bigrams.append(current_bigram)

# (4) Outside the for loop and at the end of the script, print the first five and the last five bigrams in
#     "sample_comm_tokens" in two separate statements.

print(comm_bigrams[:5])
# The first five bigrams would be: ['This thriller', 'thriller is', 'is tense', 'tense ,', ', gripping']

print(comm_bigrams[-5:])
# The last five bigrams would be: [', thrilling,', 'thrilling, and', 'and carefully', 'carefully crafted', 'crafted .']