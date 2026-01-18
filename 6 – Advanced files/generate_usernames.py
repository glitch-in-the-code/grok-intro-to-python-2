usernames = set()
results = []

with open("classlist.txt", "r") as file:
    for line in file:
        parts = line.strip().split()
        first_names = parts[:-1]
        last_name = parts[-1]
        base_username = "".join(first_names).lower()

        if base_username not in usernames:
            username = base_username
        else:
            username = first_names[0].lower() + last_name[0].lower()
            if username in usernames:
                i = 1
                while username + str(i) in usernames:
                    i += 1
                username = username + str(i)

        usernames.add(username)
        results.append(username)

for u in results:
    print(u)
