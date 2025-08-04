from Tools.VoiceCommands.CommandList import CmdList

ObjList = CmdList("Es")
ObjList.GetAllCommandsFromDB()
count = 0
while count < 3:
    ObjList.append("In","Out", count)
    count = count + 1
ObjList.ShowObjects()