from screens.opening_screen import *


def main():
    application = QApplication([])
    window = OpeningScreen()
    window.show()
    application.exec()


if __name__ == '__main__':
    main()