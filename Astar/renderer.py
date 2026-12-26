from arcade import get_window, color
from arcade.types import Color
from arcade.gl import BufferDescription
from array import array
from pyglet.math import Vec2
from pathlib import Path
from typing import Collection
from star_math import lerp

class Renderer:


    def __init__(self):
        self.ctx = None 
        self.program = None 

    def select(self):
        window = get_window()
        ctx = window.ctx

        if self.ctx is window.ctx:
            return

        shader_dir = Path(__file__).resolve().parent / "resources" / "shaders"
        self.program = ctx.load_program(
            vertex_shader=shader_dir / "vertex_uv_color_vs.glsl",
            fragment_shader=shader_dir / "vertex_uv_color_fs.glsl",
        )
        self.ctx = ctx


    def draw_quad(self, texture, av:Vec2, ac:Color, bv:Vec2, bc:Color, cv:Vec2, cc:Color, dv:Vec2, dc:Color,uv=[Vec2(0,0), Vec2(1,0), Vec2(0,1), Vec2(1,1)]):
        self.draw_triangle_strip(texture, [(av, uv[0], ac), (bv, uv[1], bc), (dv,uv[2], dc), (cv, uv[3], cc)])

    def draw_triangle_strip(self, texture, vertices:Collection[tuple[Vec2,Vec2,Color]]):
        self.select()

        vertex_buffer = self.ctx.buffer(reserve=len(vertices) * 8 * 4, usage="dynamic")
        geometry = self.ctx.geometry(
            [
                BufferDescription(
                    vertex_buffer,
                    "2f 2f 4f",
                    ("in_position", "in_uv", "in_color"),
                )
            ],
            mode=self.ctx.TRIANGLE_STRIP,
        )

        uv_left, uv_right, uv_top, uv_bottom = self._get_atlas_coordinates(texture)        
        vertex_data = array("f")
        for coord, tex_coord, color in vertices: 
            vertex_data.extend(coord)
            vertex_data.extend([lerp(tex_coord.x, uv_left, uv_right),
                                lerp(tex_coord.y, uv_top, uv_bottom)])
            vertex_data.extend(self._normalize_color(color))


        window = get_window()
        vertex_buffer.write(vertex_data)
        self.program["projection"] = window.projection
        self.program["view"] = window.view
        self.program["frag_texture"] = 0
        self.ctx.default_atlas.texture.use(0)
        with self.ctx.enabled(self.ctx.BLEND):
            geometry.render(self.program)

    @staticmethod
    def _normalize_color(rgba):
        return tuple(channel / 255 for channel in rgba)

    def _get_atlas_coordinates(self, texture):
        atlas = self.ctx.default_atlas
        if not atlas.has_texture(texture):
            atlas.add(texture)
        atlas.texture.use(0)
        
        uvs = atlas.get_texture_region_info(texture.atlas_name).texture_coordinates
        # assert that it's a rectangle
        assert(uvs[0]==uvs[4])
        assert(uvs[1]==uvs[3])
        assert(uvs[2]==uvs[6])
        assert(uvs[5]==uvs[7])
        return uvs[0],uvs[2],uvs[1],uvs[5]