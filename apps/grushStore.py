from pathlib import Path
import customtkinter as ctk
import importlib.util
import importlib.machinery
import sys

currentDir = Path(__file__).parent
rootDir = currentDir.parent
libs = rootDir / "libs"

imgFolder = rootDir / "imgs"
logo_light = imgFolder / "grushstor_logo_light.png"
logo_dark = imgFolder / "grushstor_logo_dark.png"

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

class App:
    main_imprt = load_source("mainFile", str(libs / "tempVarStorage.py"))
    
    AppName = "груша"
    appVer = "1.0"
    icons = {
        "light": logo_light,
        "dark": logo_dark
    }

    #frameAutoResize = True
    placementCoords = (0, 0)
    roost = main_imprt.getRoot()
    if roost == None:
        print("F")
    appFrame = ctk.CTkFrame(roost, width=480, height=640)
    print(main_imprt.root)



    testLbl = ctk.CTkLabel(appFrame, width=100, height=50, text="TODO")
    testLbl.place(x=0, y=0)
