"""Controls the CozyInn opening menu and screen navigation."""
import csv
#I am loading QApplication here so the main.py works
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QStackedWidget, QMessageBox, QApplication)
from ui.opening_screen import Ui_Form
from screens.base_screen import BaseScreen
from screens.gameplay_screen import GameplayScreen
from popups.menu_settings_popup import MenuSettingsPopup
from managers.music_manager import MusicManager
from managers.save_manager import SaveManager
from models.game_state import GameState

class OpeningScreen(BaseScreen):
    """Manages the main menu, settings, and gameplay screens"""
    def __init__(self) -> None:
        """Load the screens and connect navigation buttons"""
        super().__init__()

        # Initializes the managers
        self.music_manager = MusicManager()
        self.music_manager.play_music()
        self.save_manager = SaveManager()

        #creates the screen container so all the popups dont drive me crazy
        self.stacked_widget = QStackedWidget()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.stacked_widget)

#loads the ui
        self.menu_page = QWidget()
        self.menu_ui = Ui_Form()
        self.menu_ui.setupUi(self.menu_page)
        self.stacked_widget.addWidget(self.menu_page)

#loads the menu settings, sadly the settings dont carry over into the game I couldnt do that in time
        self.settings_page = MenuSettingsPopup(self, self.music_manager)
        self.stacked_widget.addWidget(self.settings_page)

#initalizes the gameplay screen
        self.gameplay_screen = None

#connects the menu buttons!
        self.menu_ui.newGameButton.clicked.connect(self.start_new_game)
        self.menu_ui.continueButton.clicked.connect(self.continue_game)
        self.menu_ui.settingsButton.clicked.connect(self.open_settings)

    def open_gameplay(self, game_state: GameState) -> None:
        """Create and display the gameplay screen"""
        try:
#remove the previous gameplay screen if one exists so it doesnt duplicate and cause problems
            if self.gameplay_screen is not None:
                self.stacked_widget.removeWidget(self.gameplay_screen)
                self.gameplay_screen.deleteLater()
                self.gameplay_screen = None

#create the gameplay screen
            self.gameplay_screen = GameplayScreen(self.music_manager,game_state)
            self.stacked_widget.addWidget(self.gameplay_screen)
            self.stacked_widget.setCurrentWidget(self.gameplay_screen)

        except Exception as error:
            #print any gameplay initialization errors
            print(f"Gameplay initialization error: {error}")

            QMessageBox.critical(self,"Game Error",f"Could not open gameplay:\n\n{error}")

    def start_new_game(self) -> None:
        """Start a completely new game"""
        try:
#creates a new game state
            game_state = GameState()
#save the new game
            self.save_manager.save_game(game_state)
#opens the game
            self.open_gameplay(game_state)

        except (OSError, csv.Error, ValueError, TypeError) as error:
            QMessageBox.critical(self,"New Game Error",f"Could not start a new game:\n\n{error}")

    def continue_game(self) -> None:
        """Load an existing save and continue the game"""
        try:
            game_state = self.save_manager.load_game()
#no save.csv found popup
        except FileNotFoundError:
            QMessageBox.warning(self,"No Save File","No saved game was found.\n""Please start a new game.")
            return
#creates a popup telling the user the save error
        except (ValueError, csv.Error, OSError, TypeError) as error:
            QMessageBox.warning(self,"Corrupt Save File","Your save file is corrupted or invalid.\n""Please start a new game.\n\n"f"Details: {error}")
            return
#opens gameplay after a successful load
        self.open_gameplay(game_state)

    def open_settings(self) -> None:
        """Display menu settings"""
        self.stacked_widget.setCurrentWidget(self.settings_page)
    def return_to_menu(self) -> None:
        """Return to the opening menu"""
        self.stacked_widget.setCurrentWidget(self.menu_page)