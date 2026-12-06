from pyglet.math import Vec3, Vec2

def from_homogeneous(v3):
    return Vec2(v3.x/v3.z, v3.y/v3.z)
