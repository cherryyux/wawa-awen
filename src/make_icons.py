"""App icons for wawa awen: the sitelen pona glyphs wawa (arms up) stacked on awen (feet planted).
Writes app/icon.svg (browser tab), app/icon-192.png, app/icon-512.png (home screen, maskable)
and app/apple-touch-icon.png (iPhone home screen), plus app/manifest.json."""
import json, os
import cairocffi as cairo

BG, ACC = '#0c0c0e', '#b79cff'
# mark geometry in its own units (x 14..86, y 4..132, centre 50,68)
ARMS = [((20, 8), (31, 40)), ((80, 8), (69, 40))]
OVAL = (50, 45, 13, 17)
LEGS = [(14, 128), (30, 128), (50, 72), (70, 128), (86, 128)]

def rgb(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))

def png(path, size, height_frac, stroke):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
    c = cairo.Context(s)
    c.set_source_rgb(*rgb(BG)); c.paint()
    k = size * height_frac / 128
    c.translate(size / 2, size / 2); c.scale(k, k); c.translate(-50, -68)
    c.set_source_rgb(*rgb(ACC)); c.set_line_width(stroke)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for a, b in ARMS:
        c.move_to(*a); c.line_to(*b)
    c.stroke()
    cx, cy, rx, ry = OVAL
    c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 1, 0, 6.2832); c.restore(); c.stroke()
    c.move_to(*LEGS[0])
    for p in LEGS[1:]:
        c.line_to(*p)
    c.stroke()
    s.write_to_png(path)

SVG = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{BG}"/><g transform="translate(32 32) scale(.36) translate(-50 -68)" fill="none" stroke="{ACC}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"><path d="M20 8L31 40M80 8L69 40"/><ellipse cx="50" cy="45" rx="13" ry="17"/><path d="M14 128H30L50 72L70 128H86"/></g></svg>
'''

if __name__ == '__main__':
    os.makedirs('app', exist_ok=True)
    open('app/icon.svg', 'w').write(SVG)
    # maskable: keep the mark inside the central safe circle
    png('app/icon-192.png', 192, .56, 8)
    png('app/icon-512.png', 512, .56, 8)
    png('app/apple-touch-icon.png', 180, .62, 8)
    json.dump({
        'name': 'wawa awen', 'short_name': 'wawa awen', 'start_url': '.', 'display': 'standalone',
        'background_color': BG, 'theme_color': BG,
        'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any maskable'},
                  {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'},
                  {'src': 'icon.svg', 'sizes': 'any', 'type': 'image/svg+xml'}],
    }, open('app/manifest.json', 'w'), indent=1)
    print('icons written')
