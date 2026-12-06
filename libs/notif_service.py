import json
from pathlib import Path
import datetime as dt
import sys

from PIL import Image
import customtkinter as ctk
import pywinstyles as pws
import importlib.util
import importlib.machinery
import os

def load_source(modname, filename):
    loader = importlib.machinery.SourceFileLoader(modname, filename)
    spec = importlib.util.spec_from_file_location(modname, filename, loader=loader)
    module = importlib.util.module_from_spec(spec)

    sys.modules[modname] = module
    
    loader.exec_module(module)
    
    return module



rootDir = Path(__file__).parent.parent
if getattr(sys, 'frozen', False):
    rootDir = Path(sys.executable).resolve().parent
jsNot = rootDir / "notif_storage.json"
libDir = rootDir / "libs"
appLoadLib = libDir / "appSupport.py"

AppDRoam = os.getenv('APPDATA')
AppDRoot = Path(AppDRoam).parent
AppDLocal = AppDRoot / "Local"
storage_F = AppDLocal / "GrushOs"

jsNot = storage_F / "notif_storage.json"

appSMod = load_source("AppSupp", f"{appLoadLib}")

cachedNotifs = {}


bindedS = []
def bindNotifAdded(funct):
    global bindedS
    bindedS.append(funct)

def notifAddedCallback(id):
    global bindedS
    for i in bindedS:
        i(id)

bindedSD = []
def bindNotifRemoved(funct):
    global bindedS
    bindedS.append(funct)

def notifAddedRemoved(id):
    global bindedS
    for i in bindedS:
        i(id)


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


def GetNotifications():
    with open(jsNot, "r", encoding="utf-8") as e: return json.load(e)

def AddNotification(notification, appName):
    global cachedNotifs

    currJson = {}
    with open(jsNot, "r", encoding="utf-8") as e: currJson = json.load(e)
   # print(currJson)


    NotifId = len(GetNotifications())+1
    currJson[NotifId] = {
        "app": appName,
        "data": notification,
        "time": getTime()
    }

    cachedNotifs[NotifId] = {
        "app": appName,
        "data": notification,
        "time": getTime()
    }
    with open(jsNot, "w", encoding="utf-8") as e: json.dump(currJson, e, indent=4)
    print("AddC")
    notifAddedCallback(NotifId)

def GetDataById(id):
    conts = GetNotifications()
    if id in conts: return conts[id]
    return None


def ClearNotifications():
    for i in GetNotifications():
        notifAddedRemoved(i) #i is the id cuz of how py handles {} for loops
    with open(jsNot, "w", encoding="utf-8") as e: json.dump({}, e)


def loadNotificationIcons(root, max_count, cached, IcoSize=45):
    gs = GetNotifications()
    index = 0
    for i in GetNotifications():
        if index+1 > max_count: continue
        data = gs[i]
        nApp = data["app"]

        icons  = appSMod.GetAppIcon(nApp, cached)
    #    print("RETURN CODE:", rc)
        l_i = icons["light"]
        d_i = icons["dark"]

        loaded_l = Image.open(l_i)
        loaded_d = Image.open(d_i)

        cim = ctk.CTkImage(light_image=loaded_l, dark_image=loaded_d, size=(IcoSize, IcoSize))
        frame = ctk.CTkLabel(root, width=IcoSize, height=IcoSize, image=cim, text="", fg_color="#000001", bg_color="#000001")

        pws.set_opacity(frame, color="#000001")
        xThing = 5+((IcoSize * index) + (index*5))

        frame.place(x=xThing, y=2.5) #IcoSize * 5 is for offset
        frame.lift()
        print(nApp, "notif loaded at x:", xThing, index)
        print(f"calc steps: 5+({IcoSize * index})+({index*5})")

        print(icons)
        index += 1


    
def loadNotificationsDrawer(root, cached, max=5,  fw=450):
    fh = 50
    index = 0
    notif_table = GetNotifications()
    for i in notif_table:
       # id = i
        data = notif_table[i]

        contents = data["data"]
        appName = data["app"]
        notifTime = data["time"]
        frameW = fw-50
        placeFrame = ctk.CTkFrame(root, width=frameW, height=fh)
        yForm = 10+(index*fh)+(index*10) #index*10 is for offset
        placeFrame.pack(anchor="w", padx=(25, 0), pady=(10, 0))


        icons  = appSMod.GetAppIcon(appName, cached)

        l_i = icons["light"]
        d_i = icons["dark"]
        
        loaded_l = Image.open(l_i)
        loaded_d = Image.open(d_i)
        
        cim = ctk.CTkImage(light_image=loaded_l, dark_image=loaded_d, size=(45, 45))
        imlbl = ctk.CTkLabel(placeFrame, width=45, height=45, image=cim, text="", fg_color="#000001", bg_color="#000001")
        
        pws.set_opacity(imlbl, color="#000001")
        imlbl.place(x=5, y=5) # end is gonnna be at ~ x=50 + 5 for offset = 55

        nameLbl = ctk.CTkLabel(placeFrame, text=f"{appName} ({notifTime})")
        nameLbl.place(x=55, y=5) #def height = 28 so 5+28 = 33+3 for offset = 36

        contentsLbl = ctk.CTkLabel(placeFrame, text=contents)
        contentsLbl.place(x=55, y=25)

        def OpenCl():
            appSMod.OpenApp(appName, None, cached)

        openBtn = ctk.CTkButton(placeFrame, text="→", width=10, height=10, command=OpenCl)
        openBtn.place(x=frameW-25, y=fh-25)

        index += 1


def selectItems(root, excpt):
    res = []
    for i in root.winfo_children():
        if not i in excpt:
            res.append()


def cleanDrawer(root, exceptions):
    for i in root.winfo_children():
        if not i in exceptions:
            i.destroy()
