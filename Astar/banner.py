from arcade import BasicSprite, get_window, Texture, Text

def create_text_ure(content):
    text = Text(text=content,x=0, y=0)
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
    def __init__(self, pos, banner_text, life):
        self.life = life 
        if label_tex:=create_text_ure(banner_text):
            super(Banner, self).__init__(center_x=pos[0], center_y=pos[1], texture=label_tex)

    def update(self, delta):
        self.life-=delta
        if self.life<=0:
            self.kill()
