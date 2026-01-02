# python

from packages.json import Json
import os

from packages.container import Container
from PySide2.QtWidgets import QWidget, QApplication


if __name__ == '__main__':
    app = QApplication([])

    # create the main window
    window = Container()
    window.show()

    # start the event loop
    app.exec()
