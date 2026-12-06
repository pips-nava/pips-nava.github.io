"""
Generates the dotted (stippled) images used on the home page.

  hero.png     a random-wave field (Berry's model of chaotic eigenfunctions)
               seen as a landscape in perspective
  chladni.png  the sand pattern of a vibrating square plate (shown in the
               portrait slot on the home page until you add a photo)

Run:  python3 scripts/make_stipple_images.py      (needs numpy and Pillow)
Change SEED, the mode numbers or the colours below to get your own images.
"""
import numpy as np
from PIL import Image

SEED = 7
PAPER = "#eee3d2"                   # must match --oat in assets/css/site.css
OXBLOOD, RUST, OCHRE, ESPRESSO = "#6e1f17", "#b5401b", "#d99a2b", "#2b1810"
OUT = "assets/images"


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def to_png(layers, shape, path, scale=2):
    """layers: list of (probability array, colour); later layers are drawn on top."""
    rng = np.random.default_rng(SEED + 1)
    img = np.empty(shape + (3,), np.uint8)
    img[:] = rgb(PAPER)
    for prob, colour in layers:
        img[rng.random(shape) < np.clip(prob, 0, 1)] = rgb(colour)
    im = Image.fromarray(img).resize((shape[1] * scale, shape[0] * scale), Image.NEAREST)
    im.quantize(colors=5, dither=Image.Dither.NONE).save(path, optimize=True)


def hero(w=1200, h=420):
    """Voxel-space rendering of a random-wave surface, then stippled."""
    rng = np.random.default_rng(SEED)
    n_waves, k = 80, 1.0
    theta = rng.uniform(0, 2 * np.pi, n_waves)
    phase = rng.uniform(0, 2 * np.pi, n_waves)
    amp = rng.normal(size=n_waves) / np.sqrt(n_waves)

    def field(x, z):
        out = np.zeros_like(x)
        for t, p, a in zip(theta, phase, amp):
            out += a * np.cos(k * (x * np.cos(t) + z * np.sin(t)) + p)
        return out

    horizon, cam_h, focal = 0.34 * h, 2.6, 0.9 * h
    cols = np.arange(w) - w / 2
    ymin = np.full(w, float(h))                  # lowest still-unfilled row per column
    shade = np.zeros((h, w))
    depth = np.zeros((h, w))
    for z in np.geomspace(1.5, 80, 800):         # near to far
        x = cols * z / focal
        env = 1.5 + 1.4 * np.tanh((z - 22) / 9)   # taller ridges far away
        y_world = env * field(x, z) * 2.2
        dz = 0.02 * z
        slope = (env * field(x, z + dz) * 2.2 - y_world) / dz
        y = np.clip(horizon - (y_world - cam_h) * focal / z, 0, h)
        light = np.clip(0.45 + 1.6 * slope, 0, 1)     # slopes facing the viewer are denser
        for c in np.nonzero(y < ymin)[0]:
            a, b = int(y[c]), int(ymin[c])
            shade[a:b, c] = light[c]
            depth[a:b, c] = z
            ymin[c] = y[c]
    sky = np.arange(h)[:, None] < ymin[None, :]
    land = ~sky
    row = np.linspace(0, 1, h)[:, None] * np.ones((1, w))
    near_fade = np.clip((depth - 1.5) / 30, 0.0, 1.0) ** 0.8      # foreground dissolves into the page
    density = np.where(land, (0.05 + 0.78 * shade) * (0.2 + 0.8 * near_fade), 0)
    density += np.where(sky, 0.42 * np.clip(1 - row / 0.32, 0, 1) ** 1.6, 0)
    rng = np.random.default_rng(SEED + 2)
    # Colour by height on screen: oxblood on the far peaks, rust in the
    # middle distance, ochre in the foreground; an ochre glow in the sky.
    u = rng.random((h, w))
    p_ox = np.clip(1.25 - 2.6 * row, 0, 1)
    p_rust = np.clip(1.0 - np.abs(row - 0.5) * 2.4, 0, 1) * (1 - p_ox)
    colour = np.where(u < p_ox, 0, np.where(u < p_ox + p_rust, 1, 2))
    land_density = np.where(land, density, 0)
    sky_density = np.where(sky, density, 0)
    layers = [
        (sky_density, OCHRE),
        (np.where(colour == 2, land_density, 0), OCHRE),
        (np.where(colour == 1, land_density, 0), RUST),
        (np.where(colour == 0, land_density, 0), OXBLOOD),
        (np.where(land & (shade > 0.9), 0.07 * near_fade, 0), ESPRESSO),
    ]
    to_png(layers, (h, w), f"{OUT}/hero.png")


def chladni(w=480, h=600, n=3, m=7):
    """Sand gathers on the nodal lines of the plate's vibration mode."""
    side = max(w, h)                       # a centred crop of the square plate
    x = (np.arange(w)[None, :] + (side - w) / 2) / side
    y = (np.arange(h)[:, None] + (side - h) / 2) / side
    u = np.cos(n * np.pi * x) * np.cos(m * np.pi * y) - np.cos(m * np.pi * x) * np.cos(n * np.pi * y)
    u2 = np.cos(2 * np.pi * x) * np.cos(9 * np.pi * y) - np.cos(9 * np.pi * x) * np.cos(2 * np.pi * y)
    nodal = np.exp(-(u / 0.12) ** 2)
    layers = [
        (0.42 + 0.22 * np.tanh(3 * u2), OCHRE),
        (0.85 * nodal, RUST),
        (0.35 * nodal ** 3, OXBLOOD),
    ]
    to_png(layers, (h, w), f"{OUT}/chladni.png")


if __name__ == "__main__":
    hero()
    chladni()
    print("wrote", f"{OUT}/hero.png", f"{OUT}/chladni.png")
