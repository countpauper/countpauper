from arcade import BasicSprite, get_window, Texture, Text, color

def create_text_ure(content, color=color.WHITE):
    text = Text(text=content,x=0, y=0, color=color)
    if text.content_width and text.content_height:
        texture = Texture.create_empty(f"banner_{content}", (text.content_width, text.content_height))
    else:
        return None
    atlas = get_window().ctx.default_atlas
    atlas.add(texture)
    with atlas.render_into(texture) as fbo:
        fbo.clear(color=(0, 0, 0, 0))
        text.draw()
    return texture

class Banner(BasicSprite):
    def __init__(self, pos, banner_text, life=1.0, color=color.WHITE):
        self.life = life 
        if label_tex:=create_text_ure(banner_text, color):
            super(Banner, self).__init__(center_x=pos[0], center_y=pos[1], texture=label_tex)

    def update(self, delta):
        self.life-=delta
        if self.life<=0:
            self.kill()
