n = int(input("Enter number of songs: "))
songs = []
for i in range(n):
    song = input("Enter song title: ")
    songs.append(song)

songs.sort()

print("Songs in alphabetical order:")
for s in songs:
    print(s)
