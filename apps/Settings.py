import customtkinter as ctk
from pathlib import Path
import importlib.machinery
import importlib.util
import sys
import datetime as dt
import json
from PIL import Image
import json
import os

def AppIdenf():
    return True # if hidden from desktop should be False, currently unused

rootF = Path(__file__).parent.parent
libF = rootF / "libs"
imgFolder = rootF / "imgs"
icoico = imgFolder / "settings_ico.png"

wp_def = imgFolder / "bg.png"
wp_red = imgFolder / "bg_futuristic.png"
wp_sce = imgFolder / "bg_new_sceu.png"

wpdP = Image.open(wp_def)
wprP = Image.open(wp_red)
wpSP = Image.open(wp_sce)

AppDRoam = os.getenv('APPDATA')
AppDRoot = Path(AppDRoam).parent
AppDLocal = AppDRoot / "Local"
storage_F = AppDLocal / "GrushOs"

osConfJsonSp = storage_F / "osConfSys.json"

datastor = rootF / "osInfo.json"

"""
def load_notif_module():
    thing = f"{libF / "notif_service.py"}"
    loader = importlib.machinery.SourceFileLoader("notif", thing)
    spec = importlib.util.spec_from_file_location("notif", thing, loader=loader)
    module = importlib.util.module_from_spec(spec)

    sys.modules["notif"] = module
    
    loader.exec_module(module)
    
    return module

notif_module = load_notif_module()
"""
wh = 480
hg = 640

prevWh = wh / 4
prevHg = hg / 4

wpdC = ctk.CTkImage(light_image=wpdP, dark_image=wpdP, size=(prevWh, prevHg))
wprC = ctk.CTkImage(light_image=wpdP, dark_image=wprP, size=(prevWh, prevHg))
wpSC = ctk.CTkImage(light_image=wpdP, dark_image=wpSP, size=(prevWh, prevHg))

def getTime():
    x = dt.datetime.now()
    
    completeTime = ""
    if x.hour < 10:
        completeTime += f"0{x.hour}"
    else:
        completeTime += f"{x.hour}"

    completeTime += ":"

    if x.minute < 10:
        completeTime += f"0{x.minute}"
    else:
        completeTime += f"{x.minute}"

    return completeTime

def RetreiveSysInfo():
    with open(datastor, "r", encoding="utf-8") as e:
        FileInf = json.load(e)
        osVer = FileInf["version"]
        osCodeName = FileInf["codename"]

        return osVer, osCodeName

moveQueue = {}

timelblSinf = None
#sinfoFr = 
def SysInfo():
    global timelblSinf
    global moveQueue

    mainRootFrame = App.appFrame

    sinfoFram = ctk.CTkFrame(mainRootFrame, width=wh, height=hg, corner_radius=0)
    sinfoFram.place(x=0, y=0)

    ver, cdn = RetreiveSysInfo()

    versionString = ctk.CTkLabel(sinfoFram, width=wh, height=10, text=f"Os version: {ver}").place(x=5, y=10)
    codenameStr = ctk.CTkLabel(sinfoFram, width=wh, height=10, text=f"Codename: {cdn}").place(x=5, y=25)

    timeStr=ctk.CTkLabel(sinfoFram, width=wh, height=10, text=f"Reported Time: {getTime()}")
    timeStr.place(x=5, y=40)
    timelblSinf = timeStr

def SysInfoTick():
    global timelblSinf
    global moveQueue

    if timelblSinf != None:
        timelblSinf.configure(text=f"Reported Time: {getTime()}")

def BgChanger():
    #wpdC
    #wprC
    #wplC

    BgCHFr = ctk.CTkFrame(App.appFrame, width=wh, height=hg, corner_radius=0)
    BgCHFr.place(x=0, y=0)

    def gtg():
        with open(osConfJsonSp, "r", encoding="utf-8") as e:
            currentSf = json.load(e)
        with open(osConfJsonSp, "w", encoding="utf-8") as e:
            modeT = currentSf["christmasMode"]
            currentSf["christmasMode"] = not modeT
            json.dump(currentSf, e)

    tgA = ctk.CTkButton(BgCHFr, height=15, width=30, text="Toggle christmas mode (requires restart)", command=gtg).place(x=5, y=15/2)

    def BgChangeFunc(Obj):
        currentSf = {}
        with open(osConfJsonSp, "r", encoding="utf-8") as e:
            currentSf = json.load(e)
        with open(osConfJsonSp, "w", encoding="utf-8") as e:
            if Obj != None and Obj.path != None:
                currentSf["currentBg"] = f"{Obj.path}"
                json.dump(currentSf, e)

    defBgL = ctk.CTkButton(BgCHFr, width=prevWh, height=prevWh, image=wpdC, hover=False, text="", corner_radius=0, fg_color="transparent", command=lambda:BgChangeFunc(defBgL))
    defBgL.place(x=30, y=30)
    defBgL.path = wp_def
    defBgL.configure(cursor="hand2")

    SceuBgL = ctk.CTkButton(BgCHFr, width=prevWh, height=prevWh, image=wpSC, hover=False, text="", corner_radius=0, fg_color="transparent", command=lambda:BgChangeFunc(SceuBgL))
    SceuBgL.place(x=40+prevWh, y=30)
    SceuBgL.path = wp_sce
    SceuBgL.configure(cursor="hand2")

    futurBgL = ctk.CTkButton(BgCHFr, width=prevWh, height=prevWh, image=wprC, hover=False, text="", corner_radius=0, fg_color="transparent", command=lambda:BgChangeFunc(futurBgL))
    futurBgL.place(x=40+prevWh+prevWh, y=30)
    futurBgL.path = wp_red
    futurBgL.configure(cursor="hand2")



def BgChT():
    pass

Sections = {
    "Info": [SysInfoTick, SysInfo],
    "BGG": [BgChT, BgChanger]
}

def updPos():
    global moveQueue
    for i in moveQueue:
        pos = moveQueue[i]

        CurrentX = int(i.place_info().get('x'))

        if CurrentX < pos:
            i.place(x=CurrentX+5)
        elif CurrentX > pos:
            i.place(x=CurrentX-5)
        elif CurrentX == pos:
            moveQueue.pop(i)


TickQueue = [updPos]

class App:
    AppName = "Settings"
    appVer = "BETA1"


    icons = {
        "light": icoico,
        "dark": icoico
    }

    placementCoords = (0, 0) # if needed you can offset
    roost = None

    def CloseEv():
        App.TtlLbl.lift()
        App.scrF.lift()

    def bactt():
        #App.TtlLbl.configure(text="backAct")
        App.CloseEv()

    def TickQueueUpd():
        for i in TickQueue:
            i()

    onBack = bactt
    tick = TickQueueUpd

    appFrame = ctk.CTkFrame(roost, width=wh, height=hg) # main app frame

    TtlLbl = ctk.CTkLabel(appFrame, width=380, height=20, text="Settings", font=("Arial", 14), corner_radius=0, anchor="nw")
    TtlLbl.place(x=0, y=0)


    scrF = ctk.CTkScrollableFrame(appFrame, width=480, height=620, corner_radius=0)
    scrF.place(x=0, y=20)



    for i in Sections:
    
        SectName = i
        SectData = Sections[i]

        tickFunc = SectData[0]
        loadFunc = SectData[1]

        TickQueue.append(tickFunc)

        HolderFrame = ctk.CTkFrame(scrF, width=wh, height=50, corner_radius=0, border_color="white")
        HolderFrame.pack(anchor="w", padx=(0, 0), pady=(10, 0))

        NameLLBBLL = ctk.CTkLabel(HolderFrame, text=SectName, width=wh-40, height=50)
        NameLLBBLL.place(x=0, y=0)

        TestLoadButton = ctk.CTkButton(HolderFrame, text="→", command=loadFunc, width=35, height=35)
        TestLoadButton.place(x=wh-37.5, y=15/2)
