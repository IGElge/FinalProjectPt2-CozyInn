from screens.opening_screen import *


def main():
    """Main function that creates the window and runs the game"""
    application = QApplication([])
    window = OpeningScreen()
    window.show()
    application.exec()


if __name__ == '__main__':
    main()