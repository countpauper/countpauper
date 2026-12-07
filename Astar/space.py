from arcade import Sprite, SpriteList

class Space:
    def __init__(self):
        self.sprites=SpriteList(use_spatial_hash=False)
        self.drawlist=[]

    def draw(self):
        for obj in self.drawlist:
            obj.draw()
        self.sprites.draw()

    def add(self, object):
        if isinstance(object, Sprite):
            self.sprites.append(object)
        elif hasattr(object, "draw"):
            self.drawlist.append(object)
        else:
            raise TypeError(f"Space object {object} is not drawable")

    def update(self, delta):
        for object in self.sprites:
            object.update(delta)

        for sprite in self.sprites:
            # sprite.update(delta_time=delta) this is dumb and uses velocity as per update frame ... 
            dp = sprite.velocity * delta
            if collision:=sprite.collision(self.sprites):
                if collision[1] < delta:
                    sprite.kill()
            else:
                sprite.center_x += dp.x
                sprite.center_y += dp.y


global space
space = Space()

