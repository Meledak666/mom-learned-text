"""Mom's first text, delivered exactly as typed."""

from pathlib import Path

FIRST_TEXT = "HI FAMILY I CAN TEXT NOW! SURPRISE 70TH FOR FRANK SATURDAY 7PM AT HOME, PARK DOWN THE STREET. DONT TELL FRANK! MOM"


def broadcast_family_chat() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(FIRST_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    broadcast_family_chat()
