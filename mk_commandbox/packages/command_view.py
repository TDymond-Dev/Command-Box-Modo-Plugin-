# python

from packages.search_field import SearchField
from PySide2.QtWidgets import QTreeWidget, QTreeWidgetItem, QFrame, QAbstractItemView
from PySide2.QtGui import QFont
from PySide2.QtCore import Qt

import lx, json
from inspect import getsourcefile
from os.path import abspath
import pathlib

from packages.json import Json

class CommandView(QTreeWidget):
    def __init__(self, parent=None):
        super(CommandView, self).__init__(parent)
        # Load Macros
        path = abspath(getsourcefile(lambda: 0))
        path = pathlib.Path(str(path))
        path = str(str(path.parent) + "\macros.json")
        self.macroFile = Json(path)

        # Setup Command View
        self.itemFont = QFont("Calibri", 12)
        self.setHeaderLabels(["Type", "Name", "Description"])
        self.header().setFont(self.itemFont)

        self.selectionModel().selectionChanged.connect(self.test)
        self.setSelectionMode(QAbstractItemView.SingleSelection)

        self.onDoubleClick = None
        self.setAlternatingRowColors(False)
        self.setFrameShape(QFrame.NoFrame)
        self.setLineWidth(QFrame.NoFrame)
        self.setRootIsDecorated(False)
        self.setColumnCount(3)
        self.setColumnWidth(0, 50)
        self.itemDoubleClicked.connect(self.onDoubleClick)

        # Import Native Commands
        cmd_svc = lx.service.Command()
        cmd_count = cmd_svc.CommandCount()

        for i in range(0, cmd_count):
            cmd = cmd_svc.CommandByIndex(i)
            try:
                name = cmd.Name()
                desc = cmd.Desc()
            except Exception as e:
                name = cmd.Name()
                desc = "none"

            buffer = cmd_svc.Usage(cmd)
            arg_list = buffer.split()
            newItem = self.__addCommand(self,["cmd", name, desc] )


            for i in range(1, len(arg_list)):
                self.__addCommand(newItem, ["", "Arg %s" % i, arg_list[i]])

        # Import Macros
        macro_data, success = self.macroFile.load()

        if success:
            for cmd in macro_data:
                newItem = self.__addCommand(self, ['mac', cmd[0]])

                for subcmd in cmd[1:]:
                    subItem = self.__addCommand(newItem,  ['cmd', subcmd])

        self.setCurrentItem(self.topLevelItem(0))


    def filter(self, text):
        text = text.split(' ')[0]
        if not text:
            return

        child_count = self.topLevelItemCount()
        for i in range(child_count):
            item = self.topLevelItem(i)
            item.setHidden(False if item.text(1).lower().startswith(text.lower()) else True)

        self.clearSelection()
        for i in range(child_count):
            item = self.topLevelItem(i)
            if not item.isHidden():
                self.setItemSelected(item, True)
                break


    def test(self, selected, deselected):
        #print("---------")
        #print("Selected: %s" % selected)
        #print("DeSelected: %s" % deselected)
        if selected:
            self.topLevelItem(selected.indexes()[0].row()).setExpanded(True)
            item = self.topLevelItem(selected.indexes()[0].row())
            self.parent().searchBar.setFocus()
        if deselected:
            self.topLevelItem(deselected.indexes()[0].row()).setExpanded(False)

    def __addCommand(self, parent, list):
        newItem = QTreeWidgetItem(parent, list)
        newItem.setFont(0, self.itemFont)
        newItem.setFont(1, self.itemFont)
        newItem.setFont(2, self.itemFont)
        return newItem