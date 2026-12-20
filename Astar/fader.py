class Fader:
    """Fades sound in and out and pans and fades them due to position to the camera."""

    def __init__(self, sound=None, volume=1.0, fade=0.0, pitch=1.0, loop=False):
        self._volume = volume   # base volume
        self._fade_speed =fade  # delta volume per second
        self._fade=1.0          # volume multiplier when fading
        self._fade_out=False    # stop sound when fade reaches 0.0
        if sound: 
            self.player = sound.play(volume=self._volume, loop=loop, speed=pitch)
        else:
            self.player = None
        
    def is_playing(self):
        if not self.player: 
            return False
        return self.player.playing

    def fade(self, speed):
        self._fade_speed = speed

    def pitch(self, _pitch):
        if self.player:
            self.player.pitch = _pitch

    def fade_out(self, speed):
        """Fade to 0.0 and then stop the sound. Speed should be <0 it t will just fade"""
        self.fade(speed)
        self._fade_out = True

    def update(self, delta):

        return self._update_fade(delta)

    def _update_fade(self,delta):
        if not self.player: 
            return False

        if not self._fade_speed:
            return True
         
        self._fade += self._fade_speed * delta 

        if self._fade<0:
            self._fade = 0.0
            self._fade_speed = 0.0
            if self._fade_out:
                self.player.delete()
                self.player = None
                return False 
        elif self._fade>1.0:
            self._fade = 1.0
            self._fade_speed = 0.0

        self.player.volume = self._volume * self._fade  
        return True


