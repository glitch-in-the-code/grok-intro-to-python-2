def main():
    mail_data = {}
    with open("mail.txt", "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            name, mail_type = line.split(",")
            if name not in mail_data:
                mail_data[name] = {"Letter": 0, "Package": 0}
            mail_data[name][mail_type] += 1

    user_name = input("Name: ").strip()

    if user_name not in mail_data:
        print("No mail")
        return

    letters = mail_data[user_name]["Letter"]
    packages = mail_data[user_name]["Package"]

    if letters == 0:
        print("No Letters")
    elif letters == 1:
        print("1 Letter")
    else:
        print(f"{letters} Letters")

    if packages == 0:
        print("No Packages")
    elif packages == 1:
        print("1 Package")
    else:
        print(f"{packages} Packages")


if __name__ == "__main__":
    main()

