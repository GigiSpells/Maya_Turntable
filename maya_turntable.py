import maya.cmds as cmds
from PySide6 import QtWidgets, QtCore
from shiboken6 import wrapInstance

import maya.OpenMayaUI as omu

def get_main_maya_win():
    main_win = omu.MQtUtil.mainWindow()
    return wrapInstance(int(main_win), QtWidgets.QWidget)


#TODO:
#email professor about "import maya.cmds" and "maya.OpenMayaUI could not be resolved"

#Render Animation
#Save images and final turntable to chosen file path
#Create a custom UI w/ Pyside6 for finetuning of turntable
#Input for file location/name
#idk if I even need to do all that. do more research ig


#Fighting for my life but I can do it!
class TurntableGUI(QtWidgets.QDialog):

    def __init__(self):
        super().__init__()
        self.turntable = Turntable()
        self.setWindowTitle("Generate Turntable")
        self.resize(300,200)
        self.create_layout()
        self.create_connections()


    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()
        self._form_ui()
        self.create_btn = QtWidgets.QPushButton("Create")
        self.main_lay.addWidget(self.create_btn)
        self.setLayout(self.main_lay)


    def _form_ui(self):

        self.form_layout = QtWidgets.QFormLayout()

        self.object_le = QtWidgets.QLineEdit()
        self.form_layout.addRow("Object:", self.object_le)

        self.frames_le = QtWidgets.QLineEdit()
        self.frames_le.setPlaceholderText(f'{self.turntable.frames}')
        self.form_layout.addRow("Frames:", self.frames_le)

        self.fps_cmbobx = QtWidgets.QComboBox()
        self.fps_cmbobx.addItems(["15","24","25","30","48","50","60"])
        self.fps_cmbobx.setCurrentIndex(1)
        self.form_layout.addRow("FPS:", self.fps_cmbobx)

        self.lin_anim_chkbx = QtWidgets.QCheckBox()
        self.lin_anim_chkbx.setChecked(True)
        self.form_layout.addRow("Linear Animation:", self.lin_anim_chkbx)

        self.main_lay.addLayout(self.form_layout)


    def create_connections(self):
        self.create_btn.clicked.connect(self.create)
  

    @QtCore.Slot()
    def create(self):
        self.turntable.obj = self.object_le.text()

        self.frames_le_txt = self.frames_le.text()
        if self.frames_le_txt.isnumeric(): 
            self.turntable.frames = int(self.frames_le.text())
        else: self.turntable.frames = self.turntable.frames

        self.turntable.fps = int(self.fps_cmbobx.currentText())

        self.turntable.length_sec = (self.turntable.frames / self.turntable.fps)

        self.turntable.create()


time_unit = {"15": "game", "24": "film", "25": "pal", "30": "ntsc",
            "48": "show", "50": "palf", "60": "ntscf",}


class Turntable():

    def __init__(self):
        self.obj = ""
        self.frames = 120
        self.fps = "24"
        self.length_sec = (self.frames / int(self.fps))


    def create_rotation(self, object):
        cmds.currentUnit(time = time_unit[f"{self.fps}"])

        cmds.setAttr(f"{object}.rotateY", 0)
        cmds.setKeyframe([object], attribute='rotateY', time=['0sec'])

        cmds.setAttr(f"{object}.rotateY", -364)
        cmds.setKeyframe([object], attribute='rotateY', time=[f'{self.length_sec}sec'])
        print(self.length_sec)

        #add code that straightens out animation graph for linear timing
        #selectKey(addTo=key time=0, time=self.frames, (object)_rotateY)?? *selects the two keys in the graph? maybe?*
        #keyTangent(inTangentType=linear, outTangentType=linear) *straightens the graph*


    def create(self):
        self.create_rotation(self.obj)