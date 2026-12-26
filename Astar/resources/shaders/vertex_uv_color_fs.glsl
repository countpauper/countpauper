#version 330

uniform sampler2D frag_texture;

in vec2 v_uv;
in vec4 v_color;

out vec4 frag_color;

void main() {
    frag_color = texture(frag_texture, v_uv) * v_color;
}
