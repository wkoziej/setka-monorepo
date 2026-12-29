# ABOUTME: The message of the clip "Nadajnik": two short red flashes and a long one.
# ABOUTME: The same rhythm runs through tools, cable, windows, ring and rods. Red is only for the message.
FLASHES = ((0, 0.45), (1, 1.45), (2, 3.6))  # start and end, in beats
SOFT = 0.12
RED = "#FF2A12"


def lit(u):
    """Light at u beats after the front of the message has come: from 0 to 1."""

    def rise(x):
        x = min(max(x / SOFT, 0), 1)
        return x * x * (3 - 2 * x)

    return sum(rise(u - a) - rise(u - b) for a, b in FLASHES)


def carry(mat, front, last, unit=1.0, strength=1.5, color=RED):
    """The material shows the message where front(frame) - s, in units, lies in a flash.

    s is the attribute of the form: metres on a cable, the number of a row, and so on.
    """
    import kit as k

    n = object.__new__(k.Nodes)  # writes into the finished material
    n.tree = mat.node_tree
    out = next(x for x in n.tree.nodes if x.type == "OUTPUT_MATERIAL")
    skin = out.inputs[0].links[0].from_socket
    s = n("ShaderNodeAttribute", out=2, attribute_name="s")
    head = n("ShaderNodeValue")
    k.move(
        n.tree, f'nodes["{head.node.name}"].outputs[0].default_value', front, None, last
    )
    u = n.math("DIVIDE", n.math("SUBTRACT", head, s), unit)
    light = None
    for a, b in FLASHES:
        part = n.math("SUBTRACT", n.span(u, a, a + SOFT), n.span(u, b, b + SOFT))
        light = part if light is None else n.math("ADD", light, part)
    glow = n("ShaderNodeEmission", {0: k.rgba(color), 1: strength})
    n.tree.links.new(
        n(
            "ShaderNodeMixShader",
            {0: n.math("MULTIPLY", light, 0.92, True), 1: skin, 2: glow},
        ),
        out.inputs[0],
    )
    return mat
