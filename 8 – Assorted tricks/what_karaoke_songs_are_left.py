file = open("songlist.txt").read()
file_split = file.splitlines()
counter = 0
songs = []

number_of_songs = int(input("How many more songs? "))

while counter < number_of_songs and file_split:
    last_song = file_split.pop()  
    print(last_song)
    songs.append(last_song)
    counter += 1