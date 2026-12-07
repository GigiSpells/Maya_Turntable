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

        self.form_lay = QtWidgets.QFormLayout()

        self.object_le = QtWidgets.QLineEdit()
        self.form_lay.addRow("Object:", self.object_le)

        self.frames_le = QtWidgets.QLineEdit()
        self.frames_le.setPlaceholderText(f'{self.turntable.frames}')
        self.form_lay.addRow("Frames:", self.frames_le)

        self.fps_cmbobx = QtWidgets.QComboBox()
        self.fps_cmbobx.addItems(["15","24","25","30","48","50","60"])
        self.fps_cmbobx.setCurrentIndex(1)
        self.form_lay.addRow("FPS:", self.fps_cmbobx)

        self.direct_form = QtWidgets.QFormLayout()
        self.clock_direct_btn = QtWidgets.QRadioButton("Clockwise")
        self.clock_direct_btn.setChecked(True)
        self.direct_form.addRow(self.clock_direct_btn)
        self.counter_direct_btn = QtWidgets.QRadioButton("Counterclockwise")
        self.direct_form.addRow(self.counter_direct_btn)
        self.direct_grpbx = QtWidgets.QGroupBox("Direction")
        self.direct_grpbx.setLayout(self.direct_form)
        self.form_lay.addRow(self.direct_grpbx)
       
        #Potentially create alternative ComboBox that lists tangent types
        #for more graph customization
        self.lin_anim_chkbx = QtWidgets.QCheckBox()
        self.lin_anim_chkbx.setChecked(True)
        self.form_lay.addRow("Linear Animation:", self.lin_anim_chkbx)

        self.main_lay.addLayout(self.form_lay)


    def create_connections(self):
        self.create_btn.clicked.connect(self.create)


    #def check_input(self):


    @QtCore.Slot()
    def create(self):
        self.turntable.obj = self.object_le.text()

        self.frames_le_txt = self.frames_le.text()
        if self.frames_le_txt.isnumeric(): 
            self.turntable.frames = int(self.frames_le.text())
        else: self.turntable.frames = self.turntable.frames

        self.turntable.fps = int(self.fps_cmbobx.currentText())

        if self.clock_direct_btn.isChecked():
            self.turntable.direction = "Clockwise"
        else:
            self.turntable.direction = "Counterclockwise"

        self.turntable.length_sec = (self.turntable.frames / self.turntable.fps)
            
        self.turntable.create()
        if self.lin_anim_chkbx.isChecked():
            self.turntable.make_anim_linear(self.turntable.obj)


time_unit = {"15": "game", "24": "film", "25": "pal", "30": "ntsc",
            "48": "show", "50": "palf", "60": "ntscf",}

direction = {"Clockwise": -364, "Counterclockwise": 364}


class Turntable():

    def __init__(self):
        self.obj = ""
        self.frames = 120
        self.fps = "24"
        self.length_sec = (self.frames / int(self.fps))
        self.direction = "Clockwise"
        

    def make_anim_linear(self,object):
        cmds.keyTangent(object, index=(0,1), attribute='rotateY',
                        inTangentType='linear', outTangentType='linear')


    def animate_rotation(self, object):
        cmds.currentUnit(time = time_unit[f"{self.fps}"])

        cmds.setAttr(f"{object}.rotateY", 0)
        cmds.setKeyframe([object], attribute='rotateY', time=['0sec'])

        cmds.setAttr(f"{object}.rotateY", direction[f"{self.direction}"])
        cmds.setKeyframe([object], attribute='rotateY', time=[f'{self.length_sec}sec'])


    def create(self):
        self.animate_rotation(self.obj)