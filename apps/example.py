import customtkinter as ctk
from pathlib import Path
import importlib.machinery
import importlib.util
import sys
import datetime as dt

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

def load_warn():
    thing = f"{libF / "injectWarning.py"}"
    loader = importlib.machinery.SourceFileLoader("injW", thing)
    spec = importlib.util.spec_from_file_location("injW", thing, loader=loader)
    module = importlib.util.module_from_spec(spec)

    sys.modules["notif"] = module
    
    loader.exec_module(module)
    
    return module

notif_module = load_notif_module()
warn_module = load_warn()

def getTime():
    x = dt.datetime.now()
    
    completeTime = ""
    if x.hour < 10:completeTime += f"0{x.hour}"
    else:completeTime += f"{x.hour}"

    completeTime += ":"

    if x.minute < 10:completeTime += f"0{x.minute}"
    else:completeTime += f"{x.minute}"

    return completeTime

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
    frameAutoResize = True #fixed thing, auto resizes the main frame to match the root's frame dimensions

    timePassed = 0

    timePassedLbl = ctk.CTkLabel(appFrame, text="0s passed since app load")
    timePassedLbl.place(x=250, y=10)

    def onBackAct():
        warn_module.warn("Info", "You pressed the back button", (480, 640), oneBtn=True)

    def AppTick():
        App.timePassed += 0.16
        App.timePassedLbl.configure(text=f"{round(App.timePassed // 6.25)}s passed since app load")

    def AppOpenFunction():
        print("App opened")

    #Important:  dont put the () after the function names
    onBack = onBackAct  
    tick = AppTick
    onOpen = AppOpenFunction #only gets called when the app is opened for the first time

    # example ctk stuff
    testLbl = ctk.CTkLabel(appFrame, width=50, height=25, text="Example label")
    testLbl.place(x=10, y=0)


    button = ctk.CTkButton(appFrame, width=50, height=25, text="Example Button").place(x=10, y=75)
    def getWarn():
        #warn(title, contents, res, callback (function, called when the user answer is received), oneBtn (default is True) )
        # res is the width and height of the app, like this: (width, height)  <-- a tuple
        # callback function receives either True or False depending on the answer, if the answer pressed is "Okay" its True, if else then its False
        # if the oneBtn argument is True then the only option is "Okay", if its False then the options are "Okay" and "Cancel"
        warn_module.warn("Warning", "this is an warning", (480, 640), oneBtn=False)

    warnButton = ctk.CTkButton(appFrame, width=50, height=25, text="Get a warning", command=getWarn).place(x=10, y=150)

    def GetNotification():
                                      #Notification contents          
        notif_module.AddNotification("Here's the notification", App.AppName)

    nb = ctk.CTkButton(appFrame, width=50, height=25, text="Get a notification", command=GetNotification).place(x=10, y=100+(25/2))
