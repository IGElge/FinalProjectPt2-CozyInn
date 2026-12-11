"""Stores Ryes dialogue + discoveries"""
RYE_DIALOGUE = {
    "start": {
        "speaker": "Rye",
        "text": "Oh goodness! This is a very charming little place. Do you perchance have any rooms available?",
        "choices": [
            ("Certainly! Here at the CozyInn, we always have room for travelers!", "welcome"),
            ("You look like you've had quite the journey. Where are you coming from?", "travel"),
        ],
    },

    "welcome": {
        "speaker": "Rye",
        "text": "Thank you! This place looks very charming. Almost like it was plucked from a storybook!",
        "choices": [
            ("Why, thank you! We've put a lot of effort and care into this place.", "like_inn"),
            ("Well, there's plenty more storybook charm waiting for you upstairs!", "room"),
        ],
    },

    "travel": {
        "speaker": "Rye",
        "text": "A terribly long way, but the roads were much easier to traverse after they were invented... well, never mind!",
        "choices": [
            ("That's an interesting way to describe your journey... I imagine you're ready to get some rest? (You feel uncertain about what Rye is implying but decides to not question her about it.)", "tired",
             "Rye appears to be more excited to explore the town than rest."),
            ("Did you find anything interesting in town on your way to the Inn?", "favorite_stop"),
        ],
    },

    "like_inn": {
        "speaker": "Rye",
        "text": "I have a good feeling about this place. Something tells me I will have to come back and have another adventure here!",
        "choices": [
            ("I'll hold you to that.", "finish"),
        ],
    },

    "room": {
        "speaker": "Rye",
        "text": " Oh, splendid. Do you perchance have indoor plumbing? Oh! Never mind me, I'd rather be surprised!",
        "choices": [
            ("Your room will have everything you need. (You feel slightly bewildered by Rye's unusual question.)", "finish"),
        ],
    },

    "tired": {
        "speaker": "Rye",
        "text": "A little, yes! Although I wouldn't mind exploring this place first.",
        "choices": [
            ("Feel free to look around as much as you'd like Rye. If you need anything, always come to the front desk.", "finish"),
        ],
    },

    "favorite_stop": {
        "speaker": "Rye",
        "text": "I found an interesting antique shop earlier. Though I saw something in the display window that I distinctly remember buying brand new.",
        "choices": [
            ("perhaps the shop owner put it there by accident? (You find Rye's observation rather eccentric but you try to dismiss the odd remark.)", "finish",
             "Rye seems to enjoy exploring the most random and exciting places."),
        ],
    },

    "finish": {
        "speaker": "Rye",
        "text": "Every adventure needs a keepsake, don't you think? Please have a little something of mine!",
        "choices": [
            ("Thank you, Rye!", "end"),
        ],
    },

    "end": {
        "speaker": "Rye",
        "text": "Anyways, it's been an absolute pleasure. I hope our paths cross again! (A strange vortex opens behind Rye. She steps inside, and it disappears a few seconds later.)",
        "choices": [],
    },
}
