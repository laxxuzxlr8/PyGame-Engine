def apply_anchors(rect, pos, anchor, surfice_size):
    sw, sh = surfice_size
    
    x = pos[0] * sw
    y = pos[1] * sh
    
    if anchor == "center":
        rect.center = (x, y)
    elif anchor == "topleft":
        rect.topleft = (x, y)
    elif anchor == "topright":
        rect.topright = (x, y)
    elif anchor == "bottomleft":
        rect.bottomleft = (x, y)
    elif anchor == "bottomright":
        rect.bottomright = (x, y)
    else:
        rect.topleft = (x, y)
    return rect