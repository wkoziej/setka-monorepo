# ABOUTME: Unit tests for alsa_links: parsing the kernel connection list and finding the app's own links.
# ABOUTME: The sample texts are real /proc/asound/seq/clients output, shortened.
import pytest

from launchpad_rc600.alsa_links import (
    LinkError,
    own_links,
    parse_links,
    port_address,
)

PAD_IN = "Launchpad Mini:Launchpad Mini MIDI 1 28:0"
PAD_OUT = "Launchpad Mini:Launchpad Mini MIDI 1 28:0"
TARGET = "RC-600:RC-600 MIDI 1 24:0"

CLIENTS = """\
Client info
  cur  clients : 11

Client   0 : "System" [Kernel Legacy]
  Port   0 : "Timer" (Rwe-) [In/Out]
    Connecting To: 143:0, 144:1
Client  24 : "RC-600" [Kernel Legacy]
  Port   0 : "RC-600 MIDI 1" (RWeX) [In/Out]
    Connected From: 131:0[r:0]
Client  28 : "Launchpad Mini" [Kernel Legacy]
  Port   0 : "Launchpad Mini MIDI 1" (RWeX) [In/Out]
    Connecting To: 129:0
    Connected From: 130:0[r:0]
Client 130 : "RtMidiOut Client" [User Legacy]
  Port   0 : "RtMidi output" (R-e-) [In]
    Connecting To: 28:0[r:0]
Client 131 : "RtMidiOut Client" [User Legacy]
  Port   0 : "RtMidi output" (R-e-) [In]
    Connecting To: 24:0[r:0]
"""

SYSTEM = {("0:0", "143:0"), ("0:0", "144:1")}
OWN = {
    "Launchpad input": ("28:0", "129:0"),
    "Launchpad LEDs": ("130:0", "28:0"),
    "target": ("131:0", "24:0"),
}
APP = set(OWN.values())


def test_parse_links_returns_source_destination_pairs():
    assert parse_links(CLIENTS) == SYSTEM | APP


def test_parse_links_without_connections_is_empty():
    assert parse_links('Client  14 : "Midi Through" [Kernel Legacy]\n') == set()


def test_port_address_is_the_name_suffix():
    assert port_address(PAD_IN) == "28:0"


def test_port_address_needs_an_alsa_name():
    with pytest.raises(LinkError, match="no ALSA address"):
        port_address("Launchpad Mini")


def test_own_links_are_the_three_connections_of_the_app():
    assert own_links(SYSTEM, SYSTEM | APP, PAD_IN, PAD_OUT, TARGET) == OWN


def test_own_links_reject_led_output_connected_to_own_input():
    looped = SYSTEM | {("130:0", "129:0"), ("131:0", "24:0")}
    with pytest.raises(LinkError) as error:
        own_links(SYSTEM, looped, PAD_IN, PAD_OUT, TARGET)
    assert "Launchpad input" in str(error.value)
    assert "Launchpad LEDs" in str(error.value)
    assert "target" not in str(error.value)


def test_own_links_ignore_connections_of_other_programs():
    """Another program was already connected to the target: it does not stand in for the app's link."""
    before = SYSTEM | {("140:0", "24:0")}
    after = before | APP - {("131:0", "24:0")}
    with pytest.raises(LinkError, match="target"):
        own_links(before, after, PAD_IN, PAD_OUT, TARGET)
