"""Controls the CozyInn gameplay screen and in-game navigation."""
from pathlib import Path
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QStackedWidget, QApplication
from ui.gameplay_screen import Ui_Gameplay
from data.guests import GUESTS
from managers.dialogue_manager import DialogueManager
from managers.save_manager import SaveManager
from managers.music_manager import MusicManager
from models.game_state import GameState
from popups.guestbook_popup import GuestbookPopup
from popups.settings_popup import SettingsPopup
from popups.exit_confirmation import ExitConfirmation


class GameplayScreen(QWidget):
    """Displays the inn, guest interactions, and navigation pages"""
    def __init__(self, music_manager: MusicManager, game_state: GameState | None = None) -> None:
        """Initializes gameplay and connects navigation buttons"""
        super().__init__()

        #initialize managers and game state
        self.music_manager = music_manager
        self.game_state = game_state if game_state is not None else GameState()
        self.save_manager = SaveManager()

        #locate the project
        self.project_folder = Path(__file__).resolve().parent.parent

        #create the stacked widget and main layout so it doesn't have a spam vibe with all the popups
        self.stacked_widget = QStackedWidget()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.stacked_widget)

        #load the ui
        self.gameplay_page = QWidget()
        self.gameplay_ui = Ui_Gameplay()
        self.gameplay_ui.setupUi(self.gameplay_page)

        #fixes the background because the background colour doesnt actually apply otherwise (css wouldnt do it without this)
        self.gameplay_page.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.stacked_widget.addWidget(self.gameplay_page)

        #creates the settings
        self.settings_page = SettingsPopup(self.game_state, self.save_manager, self.music_manager, self)
        self.stacked_widget.addWidget(self.settings_page)

        #creates guestbook pages
        self.guestbook_page = GuestbookPopup(self.game_state, self)

        #again fixes the background colour, it is beige in designer but not when its loaded so i use this
        self.guestbook_page.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.stacked_widget.addWidget(self.guestbook_page)

        #creates the exit confirmation page
        self.exit_confirmation_page = ExitConfirmation(self)

        #yet again fixes the colour
        self.exit_confirmation_page.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.stacked_widget.addWidget(self.exit_confirmation_page)

        #connects dialogue buttons
        self.gameplay_ui.choiceButton1.clicked.connect(lambda: self.advance_dialogue(0))
        self.gameplay_ui.choiceButton2.clicked.connect(lambda: self.advance_dialogue(1))

        #connect gameplay navigation buttons
        self.gameplay_ui.guestbookButton.clicked.connect(self.open_guestbook)
        self.gameplay_ui.settingsButton.clicked.connect(self.open_settings)

        #loads the settings ui to connect it and make it worky
        self.settings_page.settings_ui.closeButton.clicked.connect(self.return_to_gameplay)
        self.settings_page.settings_ui.endGameButton.clicked.connect(self.open_exit_confirmation)

        #loads the guestbook ui and connects the button to make it work
        self.guestbook_page.guestbook_ui.closeButton.clicked.connect(self.return_to_gameplay)

        #loads the exit ui and connects the buttons
        self.exit_confirmation_page.exit_ui.stayButton.clicked.connect(self.confirm_exit)
        self.exit_confirmation_page.exit_ui.exitButton.clicked.connect(self.cancel_exit)

        #set the initial window size because otherwise it doesnt know what to do with itself despite the base screen doing it
        self.setMinimumSize(1200, 800)

        #load the current guest after all pages are initialized
        self.load_guest(self.game_state.current_guest)

        #start on the gameplay page instead of the others
        self.stacked_widget.setCurrentWidget(self.gameplay_page)

    def load_guest(self, guest_id: str) -> None:
        """Loads a guest"""
        if guest_id not in GUESTS:
            raise ValueError(f"Unknown guest: {guest_id}")
        self.game_state.set_current_guest(guest_id)

        #update the background for the current guest (sorry for the janky art, I can't draw :<)
        self.update_background(guest_id)

        guest = GUESTS[guest_id]
        progress = self.game_state.get_guest_progress(guest_id)
#keeps track of the dialogue and updates it
        self.dialogue_manager = DialogueManager(guest["dialogue"], progress["current_node"])
        self.update_dialogue()

    def update_background(self, guest_id: str) -> None:
        """Change the scene background to match the current guest"""
        background_folder = self.project_folder / "assets" / "backgrounds"
        extensions = [".png", ".jpg", ".jpeg"]
        background_path = None

        #search for the guest's background image
        for extension in extensions:
            possible_path = background_folder / f"{guest_id}{extension}"

            if possible_path.is_file():
                background_path = possible_path
                break
#prints an error if the background cant be found
        if background_path is None:
            print(f"No background found for {guest_id}.")
            return

        #load the background image
        pixmap = QPixmap(str(background_path))
#has more error handling
        if pixmap.isNull():
            print(f"Could not load background: {background_path}")
            return

#display and scale the background image
        self.gameplay_ui.sceneLabel.setPixmap(pixmap)
        self.gameplay_ui.sceneLabel.setScaledContents(True)

    def update_dialogue(self) -> None:
        """Display the current guest's dialogue"""
        guest_id = self.game_state.current_guest
        guest = GUESTS[guest_id]
        guest_name = guest["name"]

#display a message if the conversation has already been completed
        if self.game_state.is_conversation_completed(guest_id):
            self.gameplay_ui.speakerLabel.setText(guest_name)
            self.gameplay_ui.dialogueLabel.setText(f"{guest_name} has settled in for the evening. You can visit your discoveries in the guestbook!")
            self.gameplay_ui.choiceButton1.hide()
            self.gameplay_ui.choiceButton2.hide()
            return

        node = self.dialogue_manager.get_current_node()

        self.gameplay_ui.speakerLabel.setText(node["speaker"])
        self.gameplay_ui.dialogueLabel.setText(node["text"])
        choices = node["choices"]

#display the finish button at the end of the dialogue
        if self.dialogue_manager.current_node == "end":
            self.gameplay_ui.choiceButton1.setText("Finish")
            self.gameplay_ui.choiceButton1.show()
            self.gameplay_ui.choiceButton2.hide()
            return

#display the available dialogue choices
        if len(choices) >= 1:
            self.gameplay_ui.choiceButton1.setText(choices[0][0])
            self.gameplay_ui.choiceButton1.show()
        else:
            self.gameplay_ui.choiceButton1.hide()

        if len(choices) >= 2:
            self.gameplay_ui.choiceButton2.setText(choices[1][0])
            self.gameplay_ui.choiceButton2.show()
        else:
            self.gameplay_ui.choiceButton2.hide()

    def advance_dialogue(self, choice_index: int) -> None:
        """Select a response or finish the conversation"""
        if self.dialogue_manager.current_node == "end":
            self.finish_conversation()
            return

        if self.dialogue_manager.select_choice(choice_index):
            guest_id = self.game_state.current_guest

#save the dialogue place
            self.game_state.set_current_node(guest_id, self.dialogue_manager.current_node)

#record new discoveries
            discovery = self.dialogue_manager.last_discovery
            if discovery:
                self.game_state.add_discovery(guest_id, discovery)
            #automatically save progress so that it will keep track of the place
            self.save_manager.save_game(self.game_state)
            self.update_dialogue()

    def finish_conversation(self) -> None:
        """Complete the current conversation and load the next guest"""
        guest_id = self.game_state.current_guest
        guest = GUESTS[guest_id]

        if self.game_state.is_conversation_completed(guest_id):
            return

#complete the conversation and unlock the postcard
        self.game_state.complete_conversation(guest_id)
        self.game_state.unlock_postcard(guest_id)

#save completed guest progress
        self.save_manager.save_game(self.game_state)

#load the next guest, if one exists
        next_guest = guest.get("next_guest")

        if next_guest is not None:
            self.load_guest(next_guest)
            self.save_manager.save_game(self.game_state)
        else:
            self.update_dialogue()

    def open_guestbook(self) -> None:
        """Display the multi-page guestbook"""
        self.guestbook_page.update_page()
        self.stacked_widget.setCurrentWidget(self.guestbook_page)

    def open_settings(self) -> None:
        """Display the settings page"""
        self.stacked_widget.setCurrentWidget(self.settings_page)

    def return_to_gameplay(self) -> None:
        """Return to the gameplay page"""
        self.stacked_widget.setCurrentWidget(self.gameplay_page)

    def open_exit_confirmation(self) -> None:
        """Display the exit confirmation page"""
        self.stacked_widget.setCurrentWidget(self.exit_confirmation_page)

    def confirm_exit(self) -> None:
        """Exit CozyInn"""
        app = QApplication.instance()
        if app is not None:
            app.quit()

    def cancel_exit(self) -> None:
        """Return to the settings page"""
        self.stacked_widget.setCurrentWidget(self.settings_page)