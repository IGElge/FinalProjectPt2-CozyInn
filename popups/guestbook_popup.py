"""Displays guest discoveries and postcard progress."""
from pathlib import Path
from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from data.guests import GUESTS
from models.game_state import GameState
from ui.guestbook_popup import Ui_Guestbook

class GuestbookPopup(QWidget):
    """Displays guest information in a guestbook"""
    def __init__(self, game_state: GameState, parent=None) -> None:
        """Load guestbook interface and initialize guests"""
        super().__init__(parent)

        self.game_state = game_state
        self.guests = list(GUESTS.keys())
#loads the ui
        self.guestbook_ui = Ui_Guestbook()
        self.guestbook_ui.setupUi(self)

        self.setWindowTitle("CozyInn - Guestbook")

#sets the paths for the postcards
        self.project_folder = Path(__file__).resolve().parent.parent
        self.postcard_folder = (
            self.project_folder / "assets" / "postcards"
        )

#start on the currently selected guest's page.
        current_guest = self.game_state.current_guest

        if current_guest in self.guests:
            self.current_page = self.guests.index(current_guest)
        else:
            self.current_page = 0

#connects the buttons
        self.guestbook_ui.previousButton.clicked.connect(self.previous_page)
        self.guestbook_ui.nextButton.clicked.connect(self.next_page)
        self.update_page()

    def update_page(self) -> None:
        """Updates the guestbook with the selected guest's info"""
        if not self.guests:
            return

        guest_id = self.guests[self.current_page]
        guest = GUESTS[guest_id]
        guest_name = guest["name"]

#updates guest information
        self.guestbook_ui.guestNameLabel.setText(guest_name)

        self.guestbook_ui.guestDescriptionLabel.setText(guest.get("description", "A guest at CozyInn."))

#updates the discoveries
        discoveries = self.game_state.get_discoveries(guest_id)

        if discoveries:
            discovery_text = "\n\n".join(discoveries)
        else:
            discovery_text = "You haven't discovered anything yet."

        self.guestbook_ui.discoveriesLabel.setText(discovery_text)

#updates the postcard info to see if its unlocked or not
        postcard_unlocked = self.game_state.has_postcard(guest_id)
        if postcard_unlocked:
#finds the postcard
            postcard_path = self.postcard_folder / f"{guest_id}.png"

            if postcard_path.is_file():
#loads the images
                pixmap = QPixmap(str(postcard_path))
#makes sure the picture loads
                if not pixmap.isNull():
#resizes the pic
                    self.guestbook_ui.postcardImageLabel.setPixmap(
                        pixmap.scaled(
                            self.guestbook_ui.postcardImageLabel.size(),
                            Qt.AspectRatioMode.KeepAspectRatio,
                            Qt.TransformationMode.SmoothTransformation
                        )
                    )

                else:
#error message if the post card is unable to be loaded
                    self.guestbook_ui.postcardImageLabel.setText("Unable to load postcard image.")
            else:
#error message if the asset is deleted/not found
                self.guestbook_ui.postcardImageLabel.setText("Postcard image not found.")
#cute text that updates when they find the card
            self.guestbook_ui.postcardStatusLabel.setText("Unlocked!")
            self.guestbook_ui.postcardMessageLabel.setText(f"A little memory from {guest_name}'s stay at CozyInn.")

        else:
#clears the postcard so that it can be locked
            self.guestbook_ui.postcardImageLabel.clear()
#sets the labels as its locked so that players must progress
            self.guestbook_ui.postcardImageLabel.setText("Postcard locked")
            self.guestbook_ui.postcardStatusLabel.setText("Locked")
            self.guestbook_ui.postcardMessageLabel.setText(f"Finish {guest_name}'s visit to earn their postcard.")

#lets the nav buttons work to flip through pages
        self.guestbook_ui.previousButton.setEnabled(self.current_page > 0)
        self.guestbook_ui.nextButton.setEnabled(self.current_page < len(self.guests) - 1)

    def next_page(self) -> None:
        """Move to the next page"""
        if self.current_page < len(self.guests) - 1:
            self.current_page += 1
            self.update_page()

    def previous_page(self) -> None:
        """Move to the past page"""
        if self.current_page > 0:
            self.current_page -= 1
            self.update_page()
