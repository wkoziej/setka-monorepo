# ABOUTME: Reads the real ALSA sequencer connections from the kernel and finds the links this app made.
# ABOUTME: Used to prove that the app is connected to the Launchpad and the target, not to a wrong port.
import re
from pathlib import Path

# rtmidi opens a port by its index in a list. When a device disappears between the listing and the
# open, the index points to another port (even the app's own input) and no error is raised. Only the
# kernel knows the real connections.
CLIENTS_FILE = Path("/proc/asound/seq/clients")

# (source address, destination address), for example ("28:0", "129:0")
Link = tuple[str, str]

_CLIENT = re.compile(r"Client +(\d+) :")
_PORT = re.compile(r"  Port +(\d+) :")
_CONNECTING = re.compile(r"    Connecting To: (.*)")
_ADDRESS = re.compile(r"\d+:\d+")


class LinkError(Exception):
    """A required MIDI connection does not exist."""


def parse_links(text: str) -> set[Link]:
    links = set()
    client = port = ""
    for line in text.splitlines():
        if m := _CLIENT.match(line):
            client = m[1]
        elif m := _PORT.match(line):
            port = m[1]
        elif m := _CONNECTING.match(line):
            links |= {(f"{client}:{port}", to[0]) for to in _ADDRESS.finditer(m[1])}
    return links


def read_links() -> set[Link]:
    return parse_links(CLIENTS_FILE.read_text())


def port_address(name: str) -> str:
    """ALSA port names from rtmidi end with the address: "Launchpad Mini:… 28:0" → "28:0"."""
    address = name.rpartition(" ")[2]
    if not _ADDRESS.fullmatch(address):
        raise LinkError(f"no ALSA address in port name {name!r}")
    return address


def own_links(
    before: set[Link], after: set[Link], pad_in: str, pad_out: str, target: str
) -> dict[str, Link]:
    """The three links that appeared when the app opened its ports, by role; LinkError if one is missing."""
    made = after - before
    found = {
        "Launchpad input": [k for k in made if k[0] == port_address(pad_in)],
        "Launchpad LEDs": [k for k in made if k[1] == port_address(pad_out)],
        "target": [k for k in made if k[1] == port_address(target)],
    }
    wrong = [role for role, links in found.items() if len(links) != 1]
    if wrong:
        raise LinkError(f"not connected: {', '.join(wrong)}")
    return {role: links[0] for role, links in found.items()}


def lost_links(links: dict[str, Link]) -> list[str]:
    """The roles whose connection no longer exists. A reconnected device does not restore it."""
    current = read_links()
    return [role for role, link in links.items() if link not in current]
