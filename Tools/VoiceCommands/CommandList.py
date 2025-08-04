from Tools.VoiceCommands.CommandsManager import CommandManager
from Tools.DatabaseLib.DatabaseManager import GetTable
import datatable as dt
import numpy as np

class CmdList:
    def __init__(self, lang):
        self.lang = lang
        self.CommandList = []
    
    def append(self, In, Out, ID):
        NewObj = CommandManager(In, Out, ID)
        self.CommandList.append(NewObj)

    def ShowObjects(self):
        if not self.CommandList:
            print("El contenedor esta vacio")
        else:
            for Obj in self.CommandList:
                print(f"- {Obj.CommandID}")  
    
    def GetAllCommandsFromDB(self):
        self.ResultTable = GetTable("C2_SPEECHRECOGNITION")
        print(self.ResultTable)
        