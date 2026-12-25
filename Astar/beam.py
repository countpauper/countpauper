from pyglet.math import Vec2
from arcade import get_window
from arcade.gl import BufferDescription
from array import array
from pathlib import Path
from star_math import first_collision, angle2rad


class Beam:
    speed = 299792458
    _render_context = None
    _program = None
    _vertex_buffer = None
    _geometry = None

    def __init__(self, ammo, pos, angle, owner):
        self.ammo = ammo 
        self.position = pos
        self.angle = angle
        self._owner = owner
        self.offset = (self.position - self._owner.position).rotate(-angle2rad(self._owner.angle))
        self.visible = False
        self.velocity = Vec2(Beam.speed, 0).rotate(angle2rad(self.angle))
        self.radius= 0.0
        self.life = self.ammo.life 

    def update(self, delta):
        self.angle = self._owner.angle 
        self.position = self._owner.position + self.offset.rotate(angle2rad(self._owner.angle))
        self.velocity = Vec2(Beam.speed, 0).rotate(angle2rad(self.angle))
        self.life -= delta
        length = self.ammo.falloff * 5
        self.end = self.position + Vec2(length,0).rotate(angle2rad(self.angle))
        return self.life > 0
    
    def draw(self):
        direction = self.end - self.position
        length = direction.length()
        if length == 0:
            return

        window = get_window()
        ctx = window.ctx
        self._ensure_renderer(ctx)

        atlas = ctx.default_atlas
        if not atlas.has_texture(self.ammo.texture):
            atlas.add(self.ammo.texture)
        uvs = atlas.get_texture_region_info(self.ammo.texture.atlas_name).texture_coordinates
        upper_left, upper_right, lower_left, lower_right = (
            uvs[0:2], uvs[2:4], uvs[4:6], uvs[6:8]
        )
        
        normal = Vec2(-direction.y, direction.x) * (self.ammo.width / (2 * length))
        start = self._normalize_color(self.ammo.color)
        end_color = self.ammo.color.replace(a=self.ammo.color.a * self.compute_falloff(length))
        end = self._normalize_color(end_color)
        vertices = array("f", (
            self.position.x + normal.x, self.position.y + normal.y, *upper_left, *start,
            self.position.x - normal.x, self.position.y - normal.y, *upper_right, *start,
            self.end.x + normal.x, self.end.y + normal.y, *lower_left, *end,
            self.end.x - normal.x, self.end.y - normal.y, *lower_right, *end,
        ))

        self._vertex_buffer.write(vertices)
        self._program["projection"] = window.projection
        self._program["view"] = window.view
        self._program["beam_texture"] = 0
        atlas.texture.use(0)
        with ctx.enabled(ctx.BLEND):
            self._geometry.render(self._program)

    @classmethod
    def _ensure_renderer(cls, ctx):
        if cls._render_context is ctx:
            return

        shader_dir = Path(__file__).resolve().parent / "resources" / "shaders"
        cls._program = ctx.load_program(
            vertex_shader=shader_dir / "beam_vs.glsl",
            fragment_shader=shader_dir / "beam_fs.glsl",
        )
        cls._vertex_buffer = ctx.buffer(reserve=4 * 8 * 4, usage="dynamic")
        cls._geometry = ctx.geometry(
            [
                BufferDescription(
                    cls._vertex_buffer,
                    "2f 2f 4f",
                    ("in_position", "in_uv", "in_color"),
                )
            ],
            mode=ctx.TRIANGLE_STRIP,
        )
        cls._render_context = ctx

    @staticmethod
    def _normalize_color(rgba):
        return tuple(channel / 255 for channel in rgba)
    
    def owner(self):
        return self._owner

    def mass(self):
        return self.ammo.mass 

    def compute_falloff(self, distance):
        falloff = distance / self.ammo.falloff
        return 1.0 / 2.0**falloff
    
    def heat(self, distance, delta):
        heat = self.ammo.heat * self.compute_falloff(distance)
        return heat * delta    # TODO distance to target and fall off

    def kinetic_damage(self, b, normal):
        return 0.0     # TODO assume energy/photon beam
    
    def elasticity(self):
        return 0.0

    def brittleness(self):
        return 0.0
    
    def hurt(self, *damage):
        return False

    def destroy(self, who, space):
        if self.sprite_lists:
            self.kill()
        self.life = 0

    def move(self, delta):
        pass

    def collision(self, sprites, delta):
        return first_collision(self, sprites, delta)

    def collide(self, against, space, hit_location, normal, delta):
        self.end = hit_location

    def trigger_released(self):
        remaining = self.life 
        self.life = 0
        return remaining 