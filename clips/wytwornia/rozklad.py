# ABOUTME: Time of a film: beats, lengths and spans of its shots. SHOTS = {name: bars}.
# ABOUTME: Works without Blender.
BAR, BEAT = 60, 15  # frames at 96 beats per minute and 24 frames per second


def beat(n):
    """Frame of the beat n of a shot; the shot starts with the beat 0."""
    return 1 + round(n * BEAT)


def spans(shots):
    """First and last film frame of each shot."""
    out, first = {}, 1
    for shot, bars in shots.items():
        out[shot] = (first, first + bars * BAR - 1)
        first += bars * BAR
    return out


def story(shots, jumps=None):
    """First frame of each shot in the time of the story. jumps = {shot: bar of the story}; the next shots go on from there."""
    out, first = {}, 1
    for shot, bars in shots.items():
        if jumps and shot in jumps:
            first = beat((jumps[shot] - 1) * BAR // BEAT)
        out[shot] = first
        first += bars * BAR
    return out


def frames(shots):
    return BAR * sum(shots.values())
