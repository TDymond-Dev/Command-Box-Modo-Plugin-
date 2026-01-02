# python

import lx

from PySide2.QtWidgets import QWidget, QVBoxLayout, QTreeWidget, QSplitter, QLabel, QPushButton, QHBoxLayout, QToolBar, QListWidget, QListWidgetItem, QInputDialog
from PySide2.QtGui import QDrag
from PySide2.QtCore import Qt, QMimeData, QEvent, QObject

from packages.search_field import SearchField
from packages.command_view import CommandView
import json, os
from inspect import getsourcefile
from os.path import abspath
import pathlib

## Bigger Text Size
## Resize Command Box Window
## Resize command view to fill command box when resizing window
## Handle empty json files when creating first macro
## if macro or command fails show dialog of error message
## sort out spacing and alignmnet of widgets
## add up and down buttons to move macro command order

class Container(QWidget):
    def __init__(self, parent=None):
        super(Container, self).__init__(parent)
        #self.setGeometry(self.x(), self.y(), 8000, 800)
        self.setFocusPolicy(Qt.StrongFocus)
        self.init = False

        self.installEventFilter(self)

        self.setLayout(QVBoxLayout())
        self.layout().setContentsMargins(5, 5, 5, 5)
        #self.layout().setSpacing(0)
        self.layout().setAlignment(Qt.AlignTop)
        self.searchBar = SearchField("Search Commands...", self.updateCommandList)
        self.searchBar.onTab = self.onSearchFieldTab
        self.searchBar.onArrow = self.onSearchBarArrow
        self.searchBar.onEval = self.onSearchBarEval
        self.macroButton = QPushButton("+")
        self.macroButton.pressed.connect(self.addCommand)
        self.topWidget = QWidget(self)
        self.topWidget.setLayout(QHBoxLayout())
        self.topWidget.layout().setContentsMargins(5, 5, 5, 5)
        self.topWidget.layout().addWidget(self.searchBar)
        self.topWidget.layout().addWidget(self.macroButton)

        self.commandView = CommandView(self)
        self.commandView.onDoubleClick = self.searchBar.evalCommand

        self.macroWidget = QWidget(self)

        self.macroWidget.hide()
        self.macroWidget.setLayout(QHBoxLayout())
        self.macroWidget.layout().setContentsMargins(5, 5, 5, 5)
        #self.macroWidget.layout().setSpacing(0)
        self.macroWidget.layout().setAlignment(Qt.AlignTop)

        self.macroToolBar = QToolBar(self.macroWidget)
        self.macroToolBar.addAction("Add")
        self.macroToolBar.addAction("Remove")
        self.macroToolBar.addAction("Clear")
        self.macroToolBar.addAction("Save")
        self.macroToolBar.actionTriggered.connect(self.macroAction)

        self.macroToolBar.setOrientation(Qt.Vertical)

        self.macroList = QListWidget(self.macroWidget)
        self.macroWidget.layout().addWidget(self.macroList)
        self.macroWidget.layout().addWidget(self.macroToolBar)





        self.layout().addWidget(self.topWidget)
        self.layout().addWidget(self.commandView)
        self.layout().addWidget(self.macroWidget)

        self.searchBar.setFocus()

    def updateCommandList(self, text):
        self.commandView.filter(text)
        print(text)

    def mousePressEvent(self, e):
        drag = QDrag(self)
        mimeData = QMimeData()

        #mimeData.setText("Hello")
        drag.setMimeData(mimeData)

        #drag.setPixmap(iconPixmap)
        dropAction = drag.exec_()
        print(e)

    def onSearchFieldTab(self):
        self.searchBar.setText(self.commandView.selectedItems()[0].text(1) + " ")
        self.commandView.selectedItems()[0].setExpanded(True)
        self.searchBar.setFocus()

    def onSearchBarArrow(self, ori):
        selIndex = self.commandView.selectedIndexes()[0].row()

        selItem = self.commandView.selectedItems()[0]


        lx.out("Index: %s" % selIndex)
        if selItem:
            if ori == 'up' and selIndex != 0:
                self.commandView.clearSelection()
                self.commandView.setItemSelected(self.commandView.itemAbove(selItem), True)
            if ori == 'down' and selIndex != self.commandView.invisibleRootItem().childCount():
                self.commandView.clearSelection()
                self.commandView.setItemSelected(self.commandView.itemBelow(selItem), True)

    def onSearchBarEval(self, text):
        if text == "":
            return

        if self.commandView.selectedItems()[0].text(0) == 'cmd':
            lx.eval(text)
        if self.commandView.selectedItems()[0].text(0) == 'mac':
            for i in range(0, self.commandView.selectedItems()[0].childCount()):
                child = self.commandView.selectedItems()[0].child(i)
                lx.eval(child.text(1))

        self.close()

    def focusOutEvent(self, e):
        print(e)

        super(Container, self).focusOutEvent(e)

    def focusInEvent(self, e):
        print(e)



    def eventFilter(self, widget, event):
        # FocusOut event
        if event.type() == QEvent.ActivationChange:
            if not self.window().isActiveWindow():
                self.close()
                return False

        if event.type() == QEvent.FocusOut:
            #self.close()
            return False

        return QObject.eventFilter(self, widget, event)

    def addCommand(self):
        if self.searchBar.text() != "":
            self.macroWidget.show()
            print(self.searchBar.text())
            self.macroList.addItem(self.searchBar.text())

    def macroAction(self, c):
        if c.text() == "Add":
            self.addCommand()
        if c.text() == "Remove":
            for item in self.macroList.selectedItems():
                self.macroList.takeItem(self.macroList.indexFromItem(item).row())
            if self.macroList.count() == 0:
                self.macroWidget.hide()


        if c.text() == "Clear":
            self.macroList.clear()
            self.macroWidget.hide()
        if c.text() == "Save":
            name, done1 = QInputDialog.getText(
                self, 'Input Dialog', 'Enter your name:')

            if done1:
                new_cmd = []
                new_cmd.append(name)
                for a in [str(self.macroList.item(i).text()) for i in range(self.macroList.count())]:
                    new_cmd.append(a)

                data, success = self.commandView.macroFile.load()
                if success:
                    data.append(new_cmd)
                    self.commandView.macroFile.save(data)

                self.macroList.clear()
                self.macroWidget.hide()