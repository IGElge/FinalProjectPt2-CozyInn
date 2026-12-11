"""Displays the in-game exit confirmation screen."""
from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt
from ui.exit_confirmation import Ui_ExitConfirmation

class ExitConfirmation(QWidget):
    """Confirms whether the player wants to exit so that it doesn't just instantly close"""
    def __init__(self, parent=None) -> None:
        """Load the generated exit confirmation interface"""
        super().__init__(parent)
#loads the ui
        self.exit_ui = Ui_ExitConfirmation()
        self.exit_ui.setupUi(self)
#sets the background css becuase for some reason it wasn't staying beige
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground,True)
