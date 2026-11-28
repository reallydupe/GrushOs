import customtkinter as ctk


def AppIdenf():
    return True # if hidden from desktop should be False, currently unused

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
