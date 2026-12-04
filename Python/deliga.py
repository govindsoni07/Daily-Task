class MusicPlay:
    def play(self):
        print("Music playing")
class Car:
    def __init__(self):
        self.player=MusicPlay()
    def paly_music(self):
        self.player.play()
c=Car()
c.paly_music()