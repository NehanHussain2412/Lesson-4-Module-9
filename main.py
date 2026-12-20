class Playlist:

    # Step 1: Constructor
    def __init__(self, name, genre):
        self.name = name
        self.genre = genre
        self.songs = []
        print("Playlist created!")

    # Step 2: Add song
    def add_song(self, song):
        if song == "":
            print("Song name cannot be empty")
        else:
            self.songs.append(song)
            print(song, "added!")

    # Step 3: Remove song
    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print(song, "removed!")
        else:
            print("Song not found!")

    # Step 4: Display songs
    def display(self):
        print("Playlist:", self.name)
        print("Genre:", self.genre)

        for song in self.songs:
            print(song)


# Create playlist
my_playlist = Playlist("Road Trip Mix", "Pop")

# Menu
while True:

    print("\n1. Add Song")
    print("2. Remove Song")
    print("3. View Playlist")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        song = input("Enter song name: ")
        my_playlist.add_song(song)

    elif choice == "2":
        song = input("Enter song to remove: ")
        my_playlist.remove_song(song)

    elif choice == "3":
        my_playlist.display()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
        