"""Registers all available guests, makes it so I don't have to hard code EVERY option for dialogue."""
from data.guests.pearl_dialogue import PEARL_DIALOGUE
from data.guests.rye_dialogue import RYE_DIALOGUE

GUESTS = {
    "pearl": {
        "name": "Pearl",
        "dialogue": PEARL_DIALOGUE,
        "next_guest": "rye"
    },
    "rye": {
        "name": "Rye",
        "dialogue": RYE_DIALOGUE,
        "next_guest": None
    }
}
