import os
from pathlib import Path
import customtkinter as ctk
import pywinstyles as pws
import importlib.util
import importlib.machinery
import sys
from PIL import Image
import time

used_res_x = 480
used_res_y = 640

currentFolder = Path(__file__).parent


if getattr(sys, 'frozen', False):
    currentFolder = Path(sys.executable).resolve().parent / "libs"

root = currentFolder.parent

imgs = root / "imgs"
placeholder_ico = imgs / "placeholder_icon.png"

warnInjectFile = root / "libs" / "injectWarning.py"

def load_source(modname, filename):
    loader = importlib.machinery.SourceFileLoader(modname, filename)
    spec = importlib.util.spec_from_file_location(modname, filename, loader=loader)
    module = importlib.util.module_from_spec(spec)

    sys.modules[modname] = module
    
    loader.exec_module(module)
    
    return module

warnModule = load_source("Wmod", f"{warnInjectFile}")

def load_source_for_conf(modname, filename):
    if modname in sys.modules:
        return sys.modules[modname]

    loader = importlib.machinery.SourceFileLoader(modname, filename)
    spec = importlib.util.spec_from_file_location(modname, filename, loader=loader)
    module = importlib.util.module_from_spec(spec)

    sys.modules[modname] = module
    
    try:
        loader.exec_module(module)
    except Exception:
        sys.modules.pop(modname, None)
        raise
    
    return module

tempVars = load_source_for_conf("tempVarss", str(currentFolder / "tempVarStorage.py"))

rootF = None
def DefineRootFrame(frame):
    global rootF
    rootF = frame


appClasses = {}

used_res_x = 480
used_res_y = 640


def GetClassByName(name, cached):
    for i in cached:
        if cached[i].AppName == name:
            return cached[i]
    return None

#too lazy to cut the "unused" thing out
def OpenApp(App, unused, cache=None):
    def appopenLogic(appClass):
        fx, fy = appClass.placementCoords

        #appClass.appFrame.configure(master=rootFrame)

        #why animation no work ):
        appClass.appFrame.place(x=fx, y=fy)
        pws.set_opacity(appClass.appFrame, 0)

        if appClass != None and hasattr(appClass, "onOpen") and callable(appClass.onOpen):
            appClass.onOpen()

        uuh = 0
        for _ in range(1, 10):
            uuh += 0.1
            print(uuh)
            pws.set_opacity(appClass.appFrame, uuh)
            time.sleep(0.01)

        pws.set_opacity(appClass.appFrame, 1)
    if cache != None:
        aCls = GetClassByName(App, cache)
        if aCls == None: return
        appopenLogic(aCls)
    if App in appClasses and cache==None:
        appopenLogic(appClasses[App])



def CloseAllApps():
    for i in appClasses:
        Tclass = appClasses[i]
        try:
            pws.set_opacity(Tclass.appFrame, 0)
        except Exception as e:
            print(f"[ERROR] Failed to close app {i} because of {e}")
prevIconPos = None

IconSize = 50

placeholder_arr = {
    "light": placeholder_ico,
    "dark": placeholder_ico
}
                 #Somehow got them messed up
grid_MaxTX = 6 #-1  #TY
grid_MaxTY = 7  #TX

loadedAppClasses = []

def Back(cached):
    for i in cached:
        classss = cached[i]
        if classss != None and hasattr(classss, "onBack") and callable(classss.onBack):
            classss.onBack()
        

def GetAppIcon(AppName, cached):
  #  print(loadedAppClasses)
    rc = 0

    appClass = GetClassByName(AppName, cached)

    appIcons = []
    print("1")
    if appClass == None: print("No classed returned by name"); return placeholder_arr
    print("22")
    if hasattr(appClass, "icons") and isinstance(appClass.icons, dict):
        rc = 1
        print("=================================================YEAH===========")
        appIcons = appClass.icons
    else: 
        print("44")
        appIcons = placeholder_arr
        print("Class has no icon dictionary")
    print("2")
    try:
        if appIcons != None:
            if len(appIcons) == 1:
                print("l1")
                singleIcon = True
                for i in appIcons:
                    firstIco = appIcons[i]
                    rc = 2
                    print("!?!?!?!?!?!?!? BREAK")
                    break
            elif len(appIcons) < 1: print("apl < 1", len(appIcons), appIcons, appClass); rc=4; appIcons = placeholder_arr
        else: print("no app icons detected"); appIcons = placeholder_arr
    
    except Exception as e: print("Exception:", e); appIcons = placeholder_arr

    if len(appIcons) <= 0:
        rc = 3
        print("No app icons loaded")
        appIcons = appClass.icons

    return appIcons 

def updatetick(cached):
#    print("1")
    for i in cached:
#        print("2", i)
        classits = cached[i]
        if classits != None and hasattr(classits, "tick") and callable(classits.tick):
            classits.tick()
 #       else:
#            print("this thing no work")


def load_app(appFile, frame=rootF, hidden=False, index=0, yoff=0, onOpen=None):
    global used_res_x
    global used_res_y
    global rootF
    try:
        if (rootF != None or frame != None) and ((index // grid_MaxTY) <= grid_MaxTX):
            print(frame)
            
            fileConts = ""
            #with open(appFile, "r", encoding = 'utf-8') as e:
            #    fileConts = e.read()
            #print(fileConts)
            #with open(currentFolder / "tempAppFile.py", "w", encoding = 'utf-8') as e:
            #    e.write(fileConts)
            AppTemp = load_source("appTemp", str(appFile))
            AppClass = AppTemp.App
            pws.set_opacity(AppClass.appFrame, 0)
        #  try:
        #      if AppClass.frameAutoResize == True:
        #          hg, hy = tempVars.GetStuff()
        #          AppClass.appFrame.configure(width=hg, height=hy)
        #  except Exception as e:
        #      print(f"[ERROR] Failed auto resizing because of: {e}")
            appClasses[appFile] = AppClass
            if hidden != True:
                singleIcon = False
                firstIco = None
                appIcons = None
                if hasattr(AppClass, "icons") and isinstance(AppClass.icons, dict):
                    appIcons = AppClass.icons
                else: appIcons = placeholder_arr

                try:
                    if appIcons != None:
                        if len(appIcons) == 1:
                            singleIcon = True
                            for i in appIcons:
                                firstIco = appIcons[i]
                                break
                        elif len(appIcons) < 1: appIcons = placeholder_arr
                    else: appIcons = placeholder_arr

                except Exception as e: appIcons = placeholder_arr

                ctkImg = None
                appName = AppClass.AppName
                if singleIcon == True:
                    ctkImg = ctk.CTkImage(light_image=Image.open(firstIco), dark_image=Image.open(firstIco), size=(IconSize, IconSize))
                else:
                    ctkImg = ctk.CTkImage(light_image=Image.open(appIcons["light"]), dark_image=Image.open(appIcons["dark"]), size=(IconSize, IconSize))

                def TempF():
                    global Frame

                    if onOpen != None:
                        onOpen()
                    try:
                        OpenApp(appFile, None)
                    except Exception as e:
                        print(f"[{appName}][Crash] Error occured: {e}")
                        warnModule.warn(f"{appName} Crashed!", f"{appName} Has encountered an error, check logs for more details", (used_res_x, used_res_y))
                
                appButton = ctk.CTkButton(frame, width=IconSize, height=IconSize, text="", command=TempF, fg_color="#000001", hover=False, corner_radius=0)
                appButton.appIco = True
                appLabel = ctk.CTkLabel(frame, width=50, height=15, text=appName, fg_color="#000001", bg_color="#000001", font=("Arial", 13))
                appLabel.appIco = True
                pws.set_opacity(appButton, color="#000001")
                pws.set_opacity(appLabel, color="#000001")
                if ctkImg != None:
                    appButton.configure(image=ctkImg)
                ty = index // grid_MaxTY

                tx = (index - (ty * grid_MaxTY)) + 0.2

                xpl = (tx*IconSize)+(5*tx)
                ypl = (ty*IconSize)+yoff+(20*ty)
                print("loading", appName, tx, ty, (tx*IconSize), (ty*IconSize)+yoff)
                appButton.place(x=xpl, y=ypl)
                appLabel.place(x=xpl+5, y=(ypl+IconSize)+5)
            loadedAppClasses.append(AppClass)
            print("imported app with name:", appName, index)
            return appClasses
        # pass #loading stuff
        else:
            print("[WARNING] Failed app loading because there is no set root frame to load into")
    except Exception as e:
        print(f"[{appFile}][Crash] Error occured: {e}")
        warnModule.warn(f"{appFile} Crashed!", f"{appFile} Has encountered an error while loading, check logs for more details", (used_res_x, used_res_y))
