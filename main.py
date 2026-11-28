import pywinstyles as pws
import customtkinter as ctk
import threading
from PIL import Image
import pathlib
import datetime
import libs.appSupport as aps
import libs.tempVarStorage as TVS 

currentDir = pathlib.Path(__file__).parent
imgsFolder = currentDir / "imgs"
appsFolder = currentDir / "apps"

ico_placeholder = imgsFolder / "placeholder_icon.png"

#------------NAVBAR Icons---------
#=====Paths=====
homeIco = imgsFolder / "home.png"
backIco = imgsFolder / "back.png"
recentIco = imgsFolder / "recent.png"

#=====PIL=====
homeImg = Image.open(homeIco)
backImg = Image.open(backIco)
recentImg = Image.open(recentIco)

plchIco = Image.open(ico_placeholder)

battery_width = 50
#------------Top icons---------
battery_ico_full_p = imgsFolder / "battery_full.png"
bt_ico_full = Image.open(battery_ico_full_p)
ctkForm_battery = ctk.CTkImage(light_image=bt_ico_full, dark_image=bt_ico_full, size=(75, 75))

#-----other-----
bg = imgsFolder / "bg.png"
bgPil = Image.open(bg)

navbarImgs = [recentImg, homeImg, backImg]

used_res_x = 480
used_res_y = 640

NavbarIco = 30
totalNavbarIco = 3
navbarPad = 30
notif_height = 50
navbar_height = notif_height

updMs = 16

confwindow = True
rootConfWindow = None

def Config_win():
    #TODO: Sinc the functions here to buttons when i start making the physical thing
    global rootConfWindow
    rootConfWindow = ctk.CTk()
    rootConfWindow.title("Debug Conf")
    rootConfWindow.geometry("300x250+650+200")

    #Buttons and other stuff are outside this function cuz ctk doesnt like threading :(

    rootConfWindow.mainloop()

root = ctk.CTk()
root.configure(fg_color="black")
root.title(f"🍐                                           project: Pear beta")
root.geometry(f"{used_res_x}x{used_res_y}")
#TVS.rw = used_res_x
#TVS.rh = used_res_y

main_frame = ctk.CTkFrame(root, width=used_res_x, height=used_res_y)
TVS.SetRoot(main_frame)
img = ctk.CTkImage(light_image=bgPil, dark_image=bgPil, size=(used_res_x, used_res_y))
bgFrame = ctk.CTkLabel(main_frame, width=used_res_x, height=used_res_y, text="", image=img)

notif_bar = ctk.CTkFrame(root, width=used_res_x-battery_width, height=notif_height, corner_radius=0)
nav_bar = ctk.CTkFrame(root, width = used_res_x, height=navbar_height, corner_radius=0)

battery_ico = ctk.CTkLabel(main_frame, text="", width=battery_width, height=battery_width, image=ctkForm_battery, fg_color="#FF0000")
placement = used_res_x-(battery_width/0.8)
battery_ico.place(x=placement, y=10)
pws.set_opacity(battery_ico, color="#FF0000")

main_frame.place(x=0, y=0)
bgFrame.place(x=0, y=0)

nav_bar.place(x=0, y=used_res_y-navbar_height)
notif_bar.place(x=0, y=0)


pws.set_opacity(nav_bar, 0.5)
pws.set_opacity(notif_bar, 0.5)

#-------Other topbar Stuff down here: ------
bprc = ctk.CTkLabel(main_frame, text="100%", width=20, height=10, bg_color="#000001")
timeLbl = ctk.CTkLabel(main_frame, text="00:00", width=20, height=10, bg_color="#000001")
bprc.place(x=used_res_x-40, y=85)
timeLbl.place(x=used_res_x-40, y=105)
pws.set_opacity(bprc, color="#000001")
pws.set_opacity(timeLbl, color="#000001")


"""
TODO:
Notifications
Normal desktop app placements
placeholder icons
manual installing
custom app file format mb?
"""

#--Navbar icons--
EstSpaceTake = (totalNavbarIco * navbarPad) + (totalNavbarIco * NavbarIco)
IcoPlacementStart = (used_res_x / 2.5) - (EstSpaceTake / 2)

navbarComp = []  #check navbar imgs dict for sequence of icos

if confwindow == True:
    threading.Thread(target=Config_win, daemon=True).start()
#===================CONF WIN WIDGETS===================
def TogglePower():
    global blackScreenMode
    blackScreenMode = not blackScreenMode

if confwindow == True:
    while rootConfWindow == None:
        pass

if confwindow == True:
    TB = ctk.CTkButton(rootConfWindow, width=100, height=50, text="Toggle Power", command=TogglePower)
    TB.place(x=10, y=10)

    percentage = ctk.CTkEntry(rootConfWindow, width=100, height=25)
    percentage.place(x=110, y=10)

#=======================THE REST=======================

def ScreenFade():
    global blackScreenMode
    blackScreenMode = True

def appClose():
    aps.CloseAllApps() 
    global isAppOpened
    isAppOpened = False

boundFuncsByIndx = {  #[recentImg, homeImg, backImg]
    2: appClose
}

index = 0
for i in navbarImgs:
    index += 1

    imageCtk = ctk.CTkImage(light_image=i, dark_image=i, size=(NavbarIco, NavbarIco))
    navbarButton = ctk.CTkButton(nav_bar, width=NavbarIco, height=NavbarIco, image=imageCtk, text="")

    currentPlacement = ((NavbarIco * index) + (index * navbarPad)) + IcoPlacementStart
    if index in boundFuncsByIndx:
        navbarButton.configure(command=boundFuncsByIndx[index])
    navbarButton.place(x = currentPlacement, y=navbar_height / 5.5)
    print(currentPlacement, NavbarIco / 2, NavbarIco, navbarPad, index, index * navbarPad)
    navbarComp.append(navbarButton)

aps.DefineRootFrame(main_frame)


blackScreenMode = False
currentOpacity = 1
fadeAnimStep = 0.1
framesPassedToUpd = 0
appsLoaded = False
import os

IconSize = 50

isAppOpened = False

targetNotifY = 0
timeSinceLastTick = 0
def Upd():
    global timeLbl
    global currentOpacity
    global blackScreenMode
    global framesPassedToUpd
    global appsLoaded
    global targetNotifY
    global isAppOpened
    global timeSinceLastTick
    timeSinceLastTick += 1
   # pws.set_opacity(main_frame, currentOpacity)

    if timeSinceLastTick >= 0:
        if isAppOpened == True:
            targetNotifY = -100
            timeSinceLastTick = 0
        else:
            timeSinceLastTick = 0
            targetNotifY = 0

    plcInf = notif_bar.place_info()
    plcY = int(plcInf.get("y"))

    if plcY < targetNotifY:
        notif_bar.place(y=plcY+1)
    elif plcY > targetNotifY:
        notif_bar.place(y=plcY-1)

    def AppActReg():
        global isAppOpened
        print("App Opened")
        isAppOpened = True

    if appsLoaded == False:
        indx = 0
        for entry in os.scandir(appsFolder):
            if entry.is_file():
                print(entry.path)
                aps.load_app(entry.path, main_frame, False, indx, notif_height+15, AppActReg)
            indx += 1
        appsLoaded = True

   # if TVS.getRoot() != None and appsLoaded == False:
   #     print(TVS.getRoot(), appsLoaded)
   #     appsLoaded = True
   #     aps.load_app(appsFolder / "grushStore.py", main_frame)

    if framesPassedToUpd >= 30:
        framesPassedToUpd = 0
        nav_bar.lift()
        notif_bar.lift()

    framesPassedToUpd += 1
    #print(framesPassedToUpd)

    if confwindow == True:
        Cprc = percentage.get()
        if Cprc != "" and not Cprc.isspace() and Cprc.isdigit():
            prcDig = int(Cprc)
            if prcDig < 0:
                prcDig = 0
            elif prcDig > 100:
                prcDig = 100
            
            bprc.configure(text=f"{round(prcDig)}%")
    x = datetime.datetime.now()

    completeTime = ""

    if blackScreenMode == True:
        if currentOpacity > 0:
            currentOpacity -= fadeAnimStep
            currentOpacity = round(currentOpacity, 1)
            pws.set_opacity(main_frame, currentOpacity)
            pws.set_opacity(root, currentOpacity)
            print(currentOpacity)
    else:
        if currentOpacity < 1:
            currentOpacity += fadeAnimStep
            currentOpacity = round(currentOpacity, 1)
            pws.set_opacity(main_frame, currentOpacity)
            pws.set_opacity(root, currentOpacity)

    if x.hour < 10:
        completeTime += f"0{x.hour}"
    else:
        completeTime += f"{x.hour}"

    completeTime += ":"

    if x.minute < 10:
        completeTime += f"0{x.minute}"
    else:
        completeTime += f"{x.minute}"

    timeLbl.configure(timeLbl.configure(text=completeTime))


    root.after(updMs, Upd)

Upd()

root.resizable(False, False)
root.mainloop()