from star_math import sigmoid 
from pyglet.math import Vec2
from arcade import Sprite, get_window

class Fader:
    """Fades sound in and out and pans and fades them due to position to the camera."""

    def __init__(self, sound=None, volume=1.0, fade=0.0, pitch=1.0, loop=False, position=None):
        self._volume = volume   # base volume
        self._fade_speed =fade  # delta volume per second
        self._fade=1.0          # volume multiplier when fading
        self._fade_out=False    # stop sound when fade reaches 0.0
        self.position=position
        if sound: 
            attenuation, pan = self.update_position()
            self.player = sound.play(volume=self._volume * attenuation, pan=pan, loop=loop, speed=pitch)
            # if position is not None:
            #     self.player.min_distance = 10.0
            #     self.player.position =(position[0], position[1], 0)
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

        attenuation, pan = self.update_position()
        self.player.volume = self._volume * self._fade * attenuation
        self.player.pan = pan
        # Regrettably pyglet/python arcade does't support pan updates 
        return True

    def update_position(self):
        if self.position is None:
            return 1.0, 0.0
        pos = self.position
        if isinstance(pos, Sprite):
            pos = pos.position
        pos = Vec2(*pos)
        vec = Vec2(*pos) - get_window().current_camera.position  
        return 1.0 - sigmoid(vec.length(), 500.0), sigmoid(vec.x, 500.0)




