import customtkinter as ctk
from pathlib import Path
import importlib.machinery
import importlib.util
import sys

def AppIdenf():
    return True # if hidden from desktop should be False, currently unused

rootF = Path(__file__).parent.parent
libF = rootF / "libs"

def load_notif_module():
    thing = f"{libF / "notif_service.py"}"
    loader = importlib.machinery.SourceFileLoader("notif", thing)
    spec = importlib.util.spec_from_file_location("notif", thing, loader=loader)
    module = importlib.util.module_from_spec(spec)

    sys.modules["notif"] = module
    
    loader.exec_module(module)
    
    return module

notif_module = load_notif_module()


class App:
    
    AppName = "Example"
    appVer = "1.0"

    """For custom icons use:
    (paths)
    icons = {
        "light": icon light,
        "dark": icon dark
    }

    """

    placementCoords = (0, 0) # if needed you can offset
    roost = None

    appFrame = ctk.CTkFrame(roost, width=480, height=640) # main app frame


    # example ctk stuff
    testLbl = ctk.CTkLabel(appFrame, width=100, height=50, text="Example label")
    testLbl.place(x=0, y=0)


    button = ctk.CTkButton(appFrame, width=100, height=50, text="Example Button").place(x=0, y=75)

    def GetNotification():
        notif_module.AddNotification("Here's the notification", "Example")

    nb = ctk.CTkButton(appFrame, width=100, height=50, text="Get a notification", command=GetNotification).place(x=0, y=100)
