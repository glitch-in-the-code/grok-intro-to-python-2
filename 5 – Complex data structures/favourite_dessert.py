vote_dict = {}

while True:
    name_vote = input("Name:vote ")
    if name_vote == "":
        break
    name, vote = name_vote.split(":")
    if vote in vote_dict:
        vote_dict[vote].append(name)
    else:
        vote_dict[vote] = [name]

for dessert, voters in vote_dict.items():
    count = len(voters)
    names = " ".join(voters)
    print(f"{dessert} {count} vote(s): {names}")

# name = "Ryle"
# print(f"hello, {name}")

        