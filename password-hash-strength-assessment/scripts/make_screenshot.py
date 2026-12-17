import sys
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_SIZE = 16
PAD = 20
TITLEBAR_H = 34
LINE_SPACING = 6

def render(title, lines, outfile, width=980):
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    line_h = FONT_SIZE + LINE_SPACING
    height = TITLEBAR_H + PAD * 2 + line_h * len(lines)

    img = Image.new("RGB", (width, height), (18, 18, 20))
    draw = ImageDraw.Draw(img)

    # Title bar
    draw.rectangle([0, 0, width, TITLEBAR_H], fill=(45, 45, 48))
    for i, (cx, color) in enumerate([(16, (255,95,86)), (36, (255,189,46)), (56,(39,201,63))]):
        draw.ellipse([cx-6, TITLEBAR_H//2-6, cx+6, TITLEBAR_H//2+6], fill=color)
    tw = draw.textlength(title, font=font)
    draw.text(((width-tw)/2, TITLEBAR_H/2 - FONT_SIZE/2), title, font=font, fill=(210,210,210))

    # Body
    y = TITLEBAR_H + PAD
    for text, color in lines:
        draw.text((PAD, y), text, font=font, fill=color)
        y += line_h

    img.save(outfile)
    print("wrote", outfile, img.size)

GREEN = (80, 220, 120)
WHITE = (225, 225, 225)
CYAN = (110, 200, 230)
YELLOW = (235, 200, 90)
GRAY = (150, 150, 150)
RED = (235, 90, 90)

if __name__ == "__main__":
    pass
