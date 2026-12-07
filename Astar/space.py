from arcade import Sprite, SpriteList

class Space:
    asteroid_radius = 3000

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

    def mass(self):
        return sum(s.mass() if hasattr(s, "mass") else 0 for s in self.sprites)

    def update(self, delta):
        for sprite in self.sprites:
            sprite.update(delta)
            # sprite.update(delta_time=delta) this is dumb and uses velocity as per update frame ... 
            if (collision:=sprite.collision(self.sprites)) and (collision[1] < delta):
                collision[0].hurt(sprite.kinetic, sprite.heat)
                sprite.kill() 
                break
            else:
                dp = sprite.velocity * delta
                sprite.center_x += dp.x
                sprite.center_y += dp.y
        print(f"total mass {self.mass()}")


global space
space = Space()

