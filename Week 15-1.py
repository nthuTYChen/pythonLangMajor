import spacy

spacy_en = spacy.load("en_core_web_sm")

training_comm = open("sources/rotten_tomatoes_training_comments.txt", encoding = "utf-8")

processed_comm = []

for comment in training_comm:
    comment_clean = comment.strip()
    tokens = spacy_en(comment)
    comment_token_list = ["^"]
    for token in tokens:
        comment_token_list.append(token.text)
    comment_token_list.append("$")
    processed_comm.append(comment_token_list)

# print(processed_comm[:5])

all_trigrams = []

for comment in processed_comm:
    for index in range(0, len(comment) - 2):
        n_1 = comment[index]
        n_2 = comment[index + 1]
        n_3 = comment[index + 2]
        # print(n_1 + " " + n_2 + " " + n_3)
        if(len(all_trigrams) == 0):
            new_trigram = {"n_1": n_1, "n_2": n_2, "n_3": n_3, "freq": 1}
            all_trigrams.append(new_trigram)
        else:
            for index in range(0, len(all_trigrams)):
                trigram = all_trigrams[index]
                if trigram["n_1"] == n_1 and trigram["n_2"] == n_2 and trigram["n_3"] == n_3:
                    trigram["freq"] += 1
                    break
                elif index == len(all_trigrams) - 1:
                    new_trigram = {"n_1": n_1, "n_2": n_2, "n_3": n_3, "freq": 1}
                    all_trigrams.append(new_trigram)

print(all_trigrams[:5])
print(len(all_trigrams))