"""Generate the Demon Roulette app icon at all sizes needed for desktop + mobile."""
from PIL import Image, ImageDraw
import math

S = 1024
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

# Dark rounded-square background (matches the training-screen #0d0d0f)
pad = 0
rad = 220
d.rounded_rectangle([pad, pad, S-pad-1, S-pad-1], radius=rad, fill=(13, 13, 15, 255))
# subtle inner border
d.rounded_rectangle([40, 40, S-41, S-41], radius=rad-30, outline=(42, 42, 50, 255), width=6)

cx, cy = S/2, S/2 - 20

# Revolver cylinder: outer ring (danger red), inner dark, 6 chambers
R_out = 300
R_in = 250
R_cham = 230
d.ellipse([cx-R_out, cy-R_out, cx+R_out, cy+R_out], fill=(220, 38, 38, 255))      # red ring
d.ellipse([cx-R_in,  cy-R_in,  cx+R_in,  cy+R_in],  fill=(24, 24, 27, 255))       # dark face
d.ellipse([cx-R_in,  cy-R_in,  cx+R_in,  cy+R_in],  outline=(255, 184, 0, 255), width=10)  # amber rim

# 6 chambers; one loaded (live = red), rest empty (dark)
n = 6
chamber_r = 62
live_index = 1
for i in range(n):
    ang = -math.pi/2 + i * (2*math.pi/n)
    px = cx + (R_cham-70) * math.cos(ang)
    py = cy + (R_cham-70) * math.sin(ang)
    if i == live_index:
        d.ellipse([px-chamber_r, py-chamber_r, px+chamber_r, py+chamber_r], fill=(220, 38, 38, 255), outline=(255, 255, 255, 255), width=8)
    else:
        d.ellipse([px-chamber_r, py-chamber_r, px+chamber_r, py+chamber_r], fill=(10, 10, 12, 255), outline=(82, 82, 91, 255), width=8)

# Center hub
d.ellipse([cx-46, cy-46, cx+46, cy+46], fill=(255, 184, 0, 255))
d.ellipse([cx-20, cy-20, cx+20, cy+20], fill=(13, 13, 15, 255))

# Little "AI brain" green dot accent (nods to the RL theme)
d.ellipse([cx+R_out-30, cy-R_out+40, cx+R_out+70, cy-R_out+140], fill=(38, 208, 124, 255), outline=(13,13,15,255), width=10)

img.save("icon.png")

# Export the sizes desktop + mobile builds want
for sz in [1024, 512, 256, 192, 180, 152, 128, 64, 32, 16]:
    img.resize((sz, sz), Image.LANCZOS).save(f"icon-{sz}.png")

# .ico for Windows (multi-size)
img.resize((256, 256), Image.LANCZOS).save("icon.ico", sizes=[(256,256),(128,128),(64,64),(32,32),(16,16)])
print("icons written")
