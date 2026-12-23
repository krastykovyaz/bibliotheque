"""Registry for the picture files art_1.py ... art_7.py: @pic("name") registers a drawing function (returns the SVG body, the caller wraps it in svg());
scene(part, paragraph, name, alt, fx, focus) says where a picture starts: part key (I..XVII), paragraph number (1-based, as in source_clean.json), alt text (EN, one sentence).
A name used again later needs no alt. fx: None | "flicker" | "rain" | "snow" | "leaves". focus: 3 camera points [[x, y], ...] in 0-1 of the picture (optional)."""
PICS, SCENES, ALT, FX, FOCUS = {}, [], {}, {}, {}


def pic(name):
    def deco(fn):
        assert name not in PICS, name
        PICS[name] = fn
        return fn
    return deco


def scene(part, paragraph, name, alt=None, fx=None, focus=None):
    SCENES.append((part, paragraph, name))
    if alt:
        ALT[name] = alt
    if fx:
        FX[name] = fx
    if focus:
        FOCUS[name] = focus
