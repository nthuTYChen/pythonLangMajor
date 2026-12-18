import json, random

trigram_file = open("sources/rotten_tomatoes_trigram.json", encoding = "utf-8")
all_trigrams = json.load(trigram_file)
trigram_file.close()

print(all_trigrams[:5])

def random_select(trigrams):
    freq_sum = 0
    for trigram in trigrams:
        freq_sum += trigram["freq"]
    for trigram in trigrams:
        trigram["prob"] = trigram["freq"] / freq_sum
    rand_prob = random.random()
    acc_prob = 0
    for trigram in trigrams:
        acc_prob += trigram["prob"]
        if acc_prob > rand_prob:
            return trigram

# selected_trigram = random_select(all_trigrams[:5])
# print(selected_trigram)

def assemble_comment():
    first_trigrams = []
    for trigram in all_trigrams:
        if trigram["n_1"] == "^":
            first_trigrams.append(trigram)
    selected_trigram = random_select(first_trigrams)
    final_comment = [selected_trigram["n_1"], selected_trigram["n_2"], selected_trigram["n_3"]]
    # print(selected_trigram)
    continue_assemble = True
    while continue_assemble:
        new_n_1 = selected_trigram["n_2"]
        new_n_2 = selected_trigram["n_3"]
        next_trigrams = []
        for trigram in all_trigrams:
            if trigram["n_1"] == new_n_1 and trigram["n_2"] == new_n_2:
                next_trigrams.append(trigram)
        if len(next_trigrams) == 0:
            continue_assemble = False
        else:
            selected_trigram = random_select(next_trigrams)
            final_comment.append(selected_trigram["n_3"])
    final_comment_str = " ".join(final_comment)
    print(final_comment_str)

for cycle in range(0, 10):
    assemble_comment()

