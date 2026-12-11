"""Manages branching dialogue for all guests."""
class DialogueManager:
    """Stores and controls the branching dialogue"""
    def __init__(self,dialogue_nodes: dict,current_node: str = "start") -> None:
        """Initialize the selected guest's dialogue"""
        self.dialogue_nodes = dialogue_nodes

        if current_node not in self.dialogue_nodes:
            current_node = "start"

        self.current_node = current_node
        self.last_discovery: str | None = None

    def get_current_node(self) -> dict:
        """Return the current dialogue"""
        return self.dialogue_nodes[self.current_node]

    def select_choice(self, choice_index: int) -> bool:
        """Tracks the response to the dialogue above"""
        choices = self.get_current_node()["choices"]

        if choice_index < 0 or choice_index >= len(choices):
            return False

        selected_choice = choices[choice_index]
        next_node = selected_choice[1]

        if next_node not in self.dialogue_nodes:
            return False
        self.last_discovery = None

        if len(selected_choice) > 2:
            self.last_discovery = selected_choice[2]

        self.current_node = next_node
        return True
