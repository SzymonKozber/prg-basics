# class definition
class Song:
   def __init__(self, performer, title, album, year):
      self.performer = performer
      self.title = title
      self.album = album
      self.year = year
   
   def __str__(self):
      return f"{self.title} {self.album} {self.performer} {self.year}"

# object creation
song1 = Song("Travis Scott", "My Eyes", "Utopia", 2023)
song2 = Song("Drake", "Pipe down", "CLB", 2019)

## object usage
print(song1)
print(song2)
