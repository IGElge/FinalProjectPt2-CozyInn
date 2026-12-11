"""Controls in-game settings and game progress."""
import csv
from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt
from managers.save_manager import SaveManager
from managers.music_manager import MusicManager
from models.game_state import GameState
from ui.settings_popup import Ui_Settings

class SettingsPopup(QWidget):
    """Controls audio, display, saving, and ending the game."""
    def __init__(self, game_state: GameState, save_manager: SaveManager, music_manager: MusicManager, parent=None) -> None:
        """Load settings interface and connect controls"""
        super().__init__(parent)

        self.game_state = game_state
        self.save_manager = save_manager
        self.music_manager = music_manager

#loads the ui file
        self.settings_ui = Ui_Settings()
        self.settings_ui.setupUi(self)

        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground,True)

#connect save button
        self.settings_ui.saveButton.clicked.connect(self.save_progress)

#connect audio controls
        self.settings_ui.volumeSlider.valueChanged.connect(self.music_manager.set_volume)
        self.settings_ui.muteCheckBox.toggled.connect(self.music_manager.toggle_mute)

#applies the audio settings
        self.music_manager.set_volume(self.settings_ui.volumeSlider.value())
        self.music_manager.toggle_mute(self.settings_ui.muteCheckBox.isChecked())

    def save_progress(self) -> None:
        """Save current game progress"""
        try:
            self.save_manager.save_game(self.game_state)
            self.settings_ui.saveButton.setText("Saved!")
#error handling for when the csv is deleted or corrupted
        except (OSError, csv.Error, ValueError, TypeError) as error:
            print(f"Could not save game: {error}")
            self.settings_ui.saveButton.setText("Save Failed")
