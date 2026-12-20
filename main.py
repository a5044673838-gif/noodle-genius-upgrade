"""One Packet, One Genius Upgrade — entry generator.

The upgrade is the egg-yolk-and-mayo emulsion, the trick behind the
viral Japanese instant-ramen hack: whisking a raw yolk and mayonnaise
with hot broth builds a glossy sauce that clings to every strand
instead of leaving the noodles swimming in thin, salty water. Yolk
lecithin and mayo emulsify with the starchy broth off the heat, so
nothing scrambles and the bowl gains body, sheen, and a silky, creamy
mouthfeel like a ramen shop's — with no extra cooking and only
ingredients most home cooks already have in the fridge door.

Entry length: 178 characters (limit: 180).
"""

from pathlib import Path

ENTRY = (
    "Whisk a raw egg yolk, a spoon of mayo, and hot broth into a glossy "
    "emulsion, toss the noodles through off the heat, and every strand "
    "comes out creamy, silky, and ramen-shop rich."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
