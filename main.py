# 1
class Animals:
    def __init__(self, type, sound):
        self.type = type
        self.sound = sound

    def make_sound(self):
        print(f"{self.type} {self.sound}")

a = Animals("Sobr", "Uzbek tili")
a.make_sound()

# 2
class Movie:
    def __init__(self, title, genre):
        self.title = title
        self.genre = genre

    def info(self):
        print(f"Film: {self.title}, Janr: {self.genre}")

a = Movie("Attak On Titan", "horor")
a.info()
