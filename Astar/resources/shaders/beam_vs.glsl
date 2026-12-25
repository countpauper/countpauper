#version 330

uniform mat4 projection;
uniform mat4 view;

in vec2 in_position;
in vec2 in_uv;
in vec4 in_color;

out vec2 v_uv;
out vec4 v_color;

void main() {
    gl_Position = projection * view * vec4(in_position, 0.0, 1.0);
    v_uv = in_uv;
    v_color = in_color;
}
