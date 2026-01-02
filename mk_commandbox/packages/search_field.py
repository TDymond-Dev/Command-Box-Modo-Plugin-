# python

from PySide2.QtCore import Qt, QEvent
from PySide2.QtWidgets import QLineEdit
from PySide2.QtGui import QFont
import lx

class SearchField(QLineEdit):
    def __init__(self, placeholder, update_f, parent=None):
        super(SearchField, self).__init__(parent)

        self.setPlaceholderText(placeholder)

        self.setFont( QFont("Calibri", 12))
        self.refresh = update_f
        self.textEdited.connect(self.onTextEdit)
        self.setAcceptDrops(True)
        self.setMouseTracking(True)

        self.setCursorMoveStyle(Qt.CursorMoveStyle.VisualMoveStyle)
        self.onTab = None
        self.onArrow = None
        self.onEval = None


    def onTextEdit(self, text):
        if self.refresh != None:
            self.refresh(text)


    def event(self, event):
        if event.type() == QEvent.KeyPress and event.key() == Qt.Key_Tab:
            self.onTab()
            self.refresh(self.text())
            return True
        if event.type() == QEvent.KeyPress and event.key() == 16777237:
            self.onArrow('down')
        if event.type() == QEvent.KeyPress and event.key() == 16777235:
            self.onArrow('up')
        if event.type() == QEvent.KeyPress and event.key() == 16777220:
            self.onEval(self.text())
        else:
            return QLineEdit.event(self, event)


    def evalCommand(self):
        lx.eval("%s" % self.text())
