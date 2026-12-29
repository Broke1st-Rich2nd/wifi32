#!/usr/bin/env python3
"""Tell a Whole Story in 32 Characters.

Writes a single Wi-Fi network name to /output/entry.txt.

The name is: "She Left Me For Better WiFi"
- 27 characters, well under the 32-character gate.
- Joke: she left the narrator -- not for another person, but for
  better Wi-Fi. The Wi-Fi is the rival.
- Story: a breakup over bad internet. The narrator's Wi-Fi was so
  slow / unreliable that his partner walked out for a better
  connection. Situation, character, and something that happened,
  all implied in seven words.
- Fresh: no FBI van, no "Pretty Fly", no stock Wi-Fi joke.
  The twist is the Wi-Fi itself as the other lover.
- Tight: every word earns its place; 27 characters, no filler.
"""

from pathlib import Path

WIFI_NAME = "She Left Me For Better WiFi"


def main() -> None:
    # Count exactly, spaces included: 27 characters.
    assert 1 <= len(WIFI_NAME) <= 32, len(WIFI_NAME)
    assert WIFI_NAME.strip() == WIFI_NAME
    # Deterministic, no network, no randomness, no environment input.
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the name, 27 bytes UTF-8.
    (out_dir / "entry.txt").write_text(WIFI_NAME, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
