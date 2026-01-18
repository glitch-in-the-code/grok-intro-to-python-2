dictionary = {
    "scissorspaper": "Scissors cut Paper",
    "paperrock": "Paper covers Rock",
    "rocklizard": "Rock crushes Lizard",
    "lizardspock": "Lizard poisons Spock",
    "spockscissors": "Spock melts Scissors",
    "scissorslizard": "Scissors decapitate Lizard",
    "lizardpaper": "Lizard eats Paper",
    "paperspock": "Paper disproves Spock",
    "spockrock": "Spock vaporizes Rock",
    "rockscissors": "Rock breaks Scissors"
}




hand_1 = input("Hand 1: ").lower() 
hand_2 = input("Hand 2: ").lower()
string_one = hand_1+hand_2
string_two = hand_2+hand_1

if hand_1 == hand_2:
    print("Tie")

for key in dictionary:
    if key == string_one:
        value = dictionary[key]
        print(value) 

    elif key == string_two:
       value = dictionary[key]
       print(value)




       
    