#python

import lx
from PySide2.QtCore import Qt
from PySide2.QtGui import QCursor
from PySide2.QtWidgets import QVBoxLayout, QApplication

import lx, lxifc, lxu

from packages.container import Container


class lxBasicWindowServer(lxifc.CustomView):

    def customview_Init(self, pane):

        if pane == None:
            return False

        custPane = lx.object.CustomPane(pane)

        if custPane.test() == False:
            return False

        # get the parent object
        parent = custPane.GetParent()

        # convert to PySide QWidget
        p = lx.getQWidget(parent)


        # Check that it suceeds
        if p != None:
            #p.setWindowFlags(Qt.Window | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
            basicWindow = Container()
            basicWindow.setWindowFlags(Qt.Window | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
            # create a layout and add our basicWindow object to our custom view
            layout = QVBoxLayout()
            layout.addWidget(basicWindow)
            layout.setContentsMargins(0, 0, 0, 0)
            p.setLayout(layout)

            basicWindow.searchBar.setFocus()
            return True

        return False


class CmdMyCustomCommand(lxu.command.BasicCommand):
    def __init__(self):
        lxu.command.BasicCommand.__init__(self)

    def cmd_Flags(self):
        return lx.symbol.fCMD_MODEL | lx.symbol.fCMD_UNDO

    def basic_Enable(self, msg):
        return True

    def cmd_Interact(self):
        pass

    def basic_Execute(self, msg, flags):
        #lx.eval("layout.createOrClose cookie:cmd_box title:CmdBox width:600 height:350 persistent:true style:standard")
        #lx.eval("customview.view CommadBoxWindow")
        basicWindow = Container()
        #basicWindow.setWindowFlags(Qt.Window | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        basicWindow.setWindowFlags(Qt.Window | Qt.WindowStaysOnTopHint)

        screen = QApplication.instance().screenAt(QCursor.pos())
        width = 600
        height = 350
        x = (screen.size().width() - width) / 2
        y = (screen.size().height() - height) / 2
        basicWindow.setGeometry(x, y, width, height)
        #basicWindow.setGeometry(50, 50, 400, 400)
        basicWindow.show()
        basicWindow.setWindowModality(Qt.ApplicationModal)
        basicWindow.searchBar.setFocus()




def createWindow():
    if (not lx.service.Platform().IsHeadless()):
        try:
            lx.bless(lxBasicWindowServer, "CommadBoxWindow")
            lx.bless(CmdMyCustomCommand, "ui.open_commandbox")

        except Exception as e:
            # Just print(e) is cleaner and more likely what you want,
            # but if you insist on printing message specifically whenever possible...
            if hasattr(e, 'message'):
                print(e.message)
            else:
                print(e)

            return

        lx.out('<CommandBox> Widget has been created, open using command <ui.open_commandbox>')

createWindow()