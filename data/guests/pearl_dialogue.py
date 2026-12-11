"""Stores all of Pearl's dialogue and paths + discoveries"""
PEARL_DIALOGUE = {
    "start": {
        "speaker": "Pearl",
        "text": "Oh! Hello! Is this where I check in?",
        "choices": [
            ("Of course! Welcome to CozyInn.", "welcome"),
            ("Are you traveling from far away?", "travel"),
        ],
    },

    "welcome": {
        "speaker": "Pearl",
        "text": "Thank you! This place looks absolutely lovely.",
        "choices": [
            ("I'm glad you like it!", "like_inn"),
            ("Let me show you your room.", "room"),
        ],
    },

    "travel": {
        "speaker": "Pearl",
        "text": "Oh, quite far! I've been traveling for days.",
        "choices": [
            ("You must be exhausted.", "tired",
             "Pearl appreciates comfort and rest."),
            ("What was your favorite stop?", "favorite_stop"),
        ],
    },

    "like_inn": {
        "speaker": "Pearl",
        "text": "I think I'll feel right at home here.",
        "choices": [
            ("I'm happy to hear that.", "finish"),
        ],
    },

    "room": {
        "speaker": "Pearl",
        "text": "That would be wonderful. Thank you!",
        "choices": [
            ("Your room is ready.", "finish"),
        ],
    },

    "tired": {
        "speaker": "Pearl",
        "text": "A little! I think a warm bed will fix that.",
        "choices": [
            ("Rest well, Pearl.", "finish"),
        ],
    },

    "favorite_stop": {
        "speaker": "Pearl",
        "text": "I found the most charming little flower shop!",
        "choices": [
            ("That sounds delightful.", "finish",
             "Pearl loves visiting flower shops"),
        ],
    },

    "finish": {
        "speaker": "Pearl",
        "text": "Thank you for being so welcoming. I have a little postcard for you!",
        "choices": [
            ("Thank you, Pearl!", "end"),
        ],
    },

    "end": {
        "speaker": "Pearl",
        "text": "I hope to see you again soon!",
        "choices": [],
    },
}
