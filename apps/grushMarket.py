from pathlib import Path
import customtkinter as ctk
import importlib.util
import importlib.machinery
import sys
from github import Github
import json
import pywinstyles as pws
from PIL import Image
g = Github()

repo = g.get_repo("reallydupe/grushStorStorage")

def isPresent(fileName, dir):
    for i in repo.get_contents(dir):
        if i.name == fileName:
            return True

    return False

def getAvailableApps():
    global repo
    contents = repo.get_contents("")
    appDirs = []

    for item in contents:
        if item.type == "dir":
            if isPresent("main.py", item.path) and isPresent("info.json", item.path):
               appDirs.append(item.path)

    return appDirs

#ContentFile.ContentFile.
"""
            data_conts_attr = repo.get_contents(f"{item.path}/info.json")
            appFile_conts_attr = repo.get_contents(f"{item.path}/main.py")
            data_conts_s = data_conts_attr.decoded_content
            #print(data_conts_s)
            data_js = json.loads(data_conts_s)
            appName = data_js["name"]
            appAuthor = data_js["author"]
            appVer = data_js["version"]
            appFName = data_js["filename"]
            print(f"App name: {appName}")
            print(f"App author: {appAuthor}")
            print(f"App version: {appVer}")
            print(f"App filename: {appFName}.py")
            print("\nApp Contents:\n", appFile_conts_attr.decoded_content)
            
"""

def downloadApp(dir, toFolder, nameFromJs):
    appFile_conts_attr = repo.get_contents(f"{dir}/main.py")
    appFile_actual = appFile_conts_attr.decoded_content

    downldFile = toFolder / nameFromJs

    with open(f"{downldFile}.py", "wb") as e:
        e.write(appFile_actual)

currentDir = Path(__file__).parent
rootDir = currentDir.parent
libs = rootDir / "libs"

appDir = rootDir / "apps"

imgFolder = rootDir / "imgs"

logo_light = imgFolder / "grushstor_logo_light.png"
logo_dark = imgFolder / "grushstor_logo_dark.png"

cfiber = imgFolder / "cfiber.png"
lthr = imgFolder / "leather.jpg"
cfiberPil = Image.open(cfiber)
lthrPil = Image.open(lthr)

def AppIdenf():
    return True # if hidden from desktop should be False

def load_source(modname, filename):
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

clicks = 0

wh = 480
rpLoad = 0


def appRefresh():
    global repo
    global rpLoad

    repo.update()
  #  repo = g.get_repo("reallydupe/grushStorStorage")
   # contents = repo.get_contents("")
    for i in getAvailableApps():
        contents = repo.get_contents("")
        jsonInfoFile = f"{i}/info.json"
        json_attr = repo.get_contents(jsonInfoFile)

        jsonContents = json_attr.decoded_content

        data_js = json.loads(jsonContents)
        appName = data_js["name"]
        appAuthor = data_js["author"]
        appVer = data_js["version"]
        appFName = data_js["filename"]

        print("thth")

        appInjFrame = ctk.CTkFrame(App.appMainFrame, width=wh, height=100, fg_color="#1A1A1A", bg_color="#1A1A1A")
        appInjFrame.pack(anchor="w", padx=(1, 0), pady=(10, 0))

        appNameC = ctk.CTkLabel(appInjFrame, text=appName, font=("Arial", 20))
        appNameC.place(x=5, y=5)
        appAuthC = ctk.CTkLabel(appInjFrame, text=appAuthor, font=("Arial", 14))
        appAuthC.place(x=5, y=30)

        def DownloadTrigger():
            AppDBUtton.configure(text="Downloading")
            downloadApp(i, appDir, appFName)
            AppDBUtton.configure(text="Installed")

        AppDBUtton = ctk.CTkButton(appInjFrame, text="Download", command=DownloadTrigger)
        AppDBUtton.place(x=wh-130, y=5) 


class App:
    
    AppName = "Grusha Market"
    appVer = "BETA1.1"
    icons = {
        "light": logo_light,
        "dark": logo_dark
    }


    def Refresh():
        for i in App.appMainFrame.winfo_children():
            i.destroy()
        appRefresh()

    onOpen = Refresh
    #frameAutoResize = True
    placementCoords = (0, 0)
    roost = None

    cfiber_text_ctk = ctk.CTkImage(light_image=cfiberPil, dark_image=cfiberPil, size=(wh, 40))
    lther_text_ctk = ctk.CTkImage(light_image=lthrPil, dark_image=lthrPil, size=(wh, 600))

    appFrame = ctk.CTkFrame(roost, width=wh, height=640, corner_radius=0)

    namingLbl = ctk.CTkLabel(appFrame, width=wh, height=40, text="Grusha Market", font=("Roboto", 24), image=cfiber_text_ctk).place(x=0, y=0)
    refreshBtn = ctk.CTkButton(appFrame, width=36, height=36, command=Refresh, text="🔄️").place(x=wh-40, y=4)
    lblBg = ctk.CTkLabel(appFrame, width=wh, height=600, text="", image=lther_text_ctk)
    lblBg.place(x=0, y=40)
    lblBg.lower()

    colorthing = "#183521"
    appMainFrame = ctk.CTkScrollableFrame(appFrame, width=wh, height=600, corner_radius=0, fg_color=colorthing, bg_color=colorthing)
    appMainFrame.place(x=0, y=40)
    #pws.set_opacity(appMainFrame, 1, colorthing)
    #pws.set_opacity(appMainFrame._parent_frame, 1, colorthing)
