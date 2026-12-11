"""Stores game progress for all guests"""
class GameState:
    """Tracks guest progress, discoveries, and postcards"""
    def __init__(self) -> None:
        """Initializes a new game starting with pearl as the first character"""
        self.current_guest: str = "pearl"
        self.guest_progress: dict[str, dict] = {}
        self.add_guest("pearl")

    def add_guest(self, guest_id: str) -> None:
        """Create a progress record for a guest if one doesn't exist"""
        if guest_id not in self.guest_progress:
            self.guest_progress[guest_id] = {
                "current_node": "start",
                "discoveries": [],
                "conversation_completed": False,
                "postcard_unlocked": False,
                "visited": False,
            }

    def set_current_guest(self, guest_id: str) -> None:
        """Set the current guest"""
        self.add_guest(guest_id)
        self.current_guest = guest_id

    def get_guest_progress(self, guest_id: str) -> dict:
        """Return a guest's progress"""
        self.add_guest(guest_id)
        return self.guest_progress[guest_id]

    def set_current_node(self, guest_id: str, node: str) -> None:
        """Update a guest's current dialogue node so that it can be saved later"""
        self.get_guest_progress(guest_id)["current_node"] = node

    def add_discovery(self, guest_id: str, discovery: str) -> None:
        """Record a discovery for a guest so that it can be displayed in the guestbook"""
        progress = self.get_guest_progress(guest_id)

        if discovery not in progress["discoveries"]:
            progress["discoveries"].append(discovery)

    def complete_conversation(self, guest_id: str) -> None:
        """Mark a guest conversation as completed"""
        progress = self.get_guest_progress(guest_id)

        progress["conversation_completed"] = True
        progress["visited"] = True

    def unlock_postcard(self, guest_id: str) -> None:
        """Unlock a guest's postcard to appear in the guestbook"""
        progress = self.get_guest_progress(guest_id)

        progress["postcard_unlocked"] = True

    def get_discoveries(self, guest_id: str) -> list[str]:
        """Return discoveries for a guest in the guestbook"""
        return self.get_guest_progress(guest_id)["discoveries"]

    def has_postcard(self, guest_id: str) -> bool:
        """Check whether a guest's postcard is unlocked to be tracked in the guestbook"""
        return self.get_guest_progress(guest_id)["postcard_unlocked"]

    def is_conversation_completed(self, guest_id: str) -> bool:
        """Check whether a guest's conversation is completed"""
        return self.get_guest_progress(guest_id)["conversation_completed"]
