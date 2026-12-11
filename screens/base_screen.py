from PyQt6.QtWidgets import QWidget

class BaseScreen(QWidget):
    """the base screen to then have stuff on top of it, sets the size min and max"""
    def __init__(self) -> None:
        """Initializes the main window with minimum size and maximum size as well as a window title"""
        super().__init__()

        self.resize(1200, 800)
        self.setMinimumSize(900, 600)
        self.setWindowTitle("CozyInn")