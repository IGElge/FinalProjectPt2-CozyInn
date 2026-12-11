"""Opening menu settings, though it does not keep the settings in the actual game"""
from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtCore import Qt
from managers.music_manager import MusicManager
from ui.menu_settings_popup import Ui_menuSettings


class MenuSettingsPopup(QWidget):
    """controls the settings accessed from the opening menu"""
    def __init__(self, music_manager: MusicManager, parent=None) -> None:
        """Load menu settings interface and connect buttons"""
        super().__init__(parent)
        self.music_manager = music_manager

#Loads the ui
        self.settings_ui = Ui_menuSettings()
        self.settings_ui.setupUi(self)

        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground,True)
        self.setWindowTitle("CozyInn - Settings")

#connect volume and mute controls
        self.settings_ui.volumeSlider.valueChanged.connect(self.music_manager.set_volume)
        self.settings_ui.muteCheckBox.toggled.connect(self.music_manager.toggle_mute)

#connect popup buttons
        self.settings_ui.closeButton.clicked.connect(parent.return_to_menu)
        self.settings_ui.endGameButton.clicked.connect(QApplication.instance().quit)
