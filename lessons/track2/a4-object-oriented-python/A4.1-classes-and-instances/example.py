class Playlist:
    max_tracks = 3                      # class attribute: shared by every playlist

    def __init__(self, name):
        self.name = name                # instance attributes: one set per object
        self.tracks = []

    def add(self, title):
        if len(self.tracks) >= self.max_tracks:
            raise ValueError(f"{self.name} is full")
        self.tracks.append(title)
        return self                     # returning self allows chaining

    def describe(self):
        return f"{self.name}: {', '.join(self.tracks) or 'empty'}"


road = Playlist("Road trip")
road.add("Highway").add("Sunset")
gym = Playlist("Gym")
print(road.describe())
print(gym.describe())
print(road.max_tracks, Playlist.max_tracks)
try:
    road.add("Tunnel").add("Bridge")
except ValueError as e:
    print("Error:", e)
print(road.tracks)