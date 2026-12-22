import cairocffi as cairo, math, sys
from figure import draw, place, bbox
from poses import POSES
names = sys.argv[1:] or list(POSES)
cols = 6; cw, ch = 330, 300; S = 115
rows = math.ceil(len(names)/cols)
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, cols*cw, rows*ch)
ctx = cairo.Context(surf)
ctx.set_source_rgb(0.95,0.96,0.94); ctx.paint()
for i, n in enumerate(names):
    cx = (i%cols)*cw + cw/2; fy = (i//cols)*ch + ch - 40
    p = POSES[n]
    ctx.set_source_rgb(0.75,0.82,0.77); ctx.rectangle((i%cols)*cw+15, fy, cw-30, 4); ctx.fill()
    if p.get('top'):
        x0,y0,x1,y1 = bbox(p); X = cx-(x0+x1)/2*S; Y = fy-120+ (y0+y1)/2*S
    else:
        X, Y = place(p, S, cx, fy)
    draw(ctx, p, X, Y, S, (0.18,0.36,0.31), (0.50,0.64,0.58))
    ctx.set_source_rgb(0.2,0.2,0.2); ctx.select_font_face('Inter'); ctx.set_font_size(18)
    ctx.move_to((i%cols)*cw+15, fy+28); ctx.show_text(n)
surf.write_to_png('sheet.png')
print(len(names))
