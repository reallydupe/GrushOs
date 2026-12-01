import pywinstyles as pws
import customtkinter as ctk
import threading
from PIL import Image
import pathlib
import datetime
import libs.appSupport as aps
import libs.tempVarStorage as TVS 
import libs.notif_service as nServ
import os

currentDir = pathlib.Path(__file__).parent
imgsFolder = currentDir / "imgs"
appsFolder = currentDir / "apps"

ico_placeholder = imgsFolder / "placeholder_icon.png"

AppDRoam = os.getenv('APPDATA')
AppDRoot = pathlib.Path(AppDRoam).parent
AppDLocal = AppDRoot / "Local"
storage_F = AppDLocal / "GrushOs"

os.makedirs(storage_F, exist_ok=True)

notifJs = storage_F / "notif_storage.json"

if not notifJs.exists():
    with open(notifJs, "w") as e:
        e.write("{}")

#------------NAVBAR Icons---------
#=====Paths=====
homeIco = imgsFolder / "home.png"
backIco = imgsFolder / "back.png"
recentIco = imgsFolder / "recent.png"
notif_slider = imgsFolder / "notif_bar_button.png"

#=====PIL=====
homeImg = Image.open(homeIco)
backImg = Image.open(backIco)
recentImg = Image.open(recentIco)
nPil = Image.open(notif_slider)

plchIco = Image.open(ico_placeholder)

battery_width = 50
#------------Top icons---------
battery_ico_full_p = imgsFolder / "battery_full.png"
bt_ico_full = Image.open(battery_ico_full_p)
ctkForm_battery = ctk.CTkImage(light_image=bt_ico_full, dark_image=bt_ico_full, size=(75, 75))

#-----other-----
bg = imgsFolder / "bg.png"
bgPil = Image.open(bg)

navbarImgs = [recentImg, homeImg, backImg, nPil]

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
manual installing
custom app file format maybe?
"""

#--Navbar icons--
EstSpaceTake = (totalNavbarIco * navbarPad) + (totalNavbarIco * NavbarIco)
IcoPlacementStart = (used_res_x / 2.5) - (EstSpaceTake / 2) - 30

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

move_queue = {}  #format = Elelement: YPos



blackScreenMode = False
currentOpacity = 1
fadeAnimStep = 0.1
framesPassedToUpd = 0
appsLoaded = False

IconSize = 50

isAppOpened = False

targetNotifY = 0
timeSinceLastTick = 0

def notifAdded(unused=None):
    #unused thing is the notification id
    nServ.cleanDrawer(notif_bar, None)
    nServ.loadNotificationIcons(notif_bar, 8, cachedClasses)

def AppActReg():
    global isAppOpened
    print("App Opened")
    isAppOpened = True
    notifAdded()
    

cachedClasses = []
if appsLoaded == False:
    indx = 0
    for entry in os.scandir(appsFolder):
        if entry.is_file():
            print(entry.path)
            cachedClasses = aps.load_app(entry.path, main_frame, False, indx, notif_height+15, AppActReg)
        indx += 1
    appsLoaded = True

excptBtn = None
notifDrawer = None
drawer_stat = False

def close_drawer():
    global move_queue
    global notifDrawer
    global excptBtn
    global drawer_stat

    nServ.cleanDrawer(notifDrawer, excptBtn)
    move_queue[notifDrawer]=-used_res_y-20
    
    drawer_stat = False
    print(move_queue)


def drawer_Open():
    global excptBtn
    global notifDrawer
    global drawer_stat
    if drawer_stat == True: return
    if notifDrawer == None: notifDrawer = ctk.CTkScrollableFrame(root, width=used_res_x-30, height=used_res_y, fg_color="white")
    if excptBtn == None: excptBtn=ctk.CTkButton(notifDrawer, text="Close", command=close_drawer)
    excptBtn.pack(anchor="w", padx=(25, 0), pady=(10, 0))
    pws.set_opacity(notifDrawer._parent_frame, value=0.7)
    notifDrawer.place(x=15, y=-used_res_y)


    nServ.loadNotificationsDrawer(notifDrawer, cachedClasses, 10)

    move_queue[notifDrawer]=0

    
    drawer_stat = True



boundFuncsByIndx = {  #[recentImg, homeImg, backImg, notifButton]
    2: appClose,
    4: drawer_Open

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



nServ.loadNotificationIcons(notif_bar, 8, cachedClasses)



nServ.bindNotifAdded(notifAdded)
nServ.bindNotifRemoved(notifAdded)



def Upd():
    global timeLbl
    global currentOpacity
    global blackScreenMode
    global framesPassedToUpd
    global appsLoaded
    global targetNotifY
    global isAppOpened
    global timeSinceLastTick
    global move_queue
    timeSinceLastTick += 1
   # pws.set_opacity(main_frame, currentOpacity)

#    print("mkv", move_queue)
    try:
        for element in move_queue:
     #       print("moving", element)
        #  print("plinf", element.place_info())
            plinf = element._parent_frame.place_info()
    #        print("plinf", element.place_info())
        # if len(plinf) == 0: continue
            TargetYPos = move_queue[element]
        #   CurrentyPos = int(element.place_info().get("y"))
            CurrentyPos = int(plinf.get("y"))
   #         print("element", CurrentyPos, TargetYPos)
            if CurrentyPos < TargetYPos:
                element.place(y=CurrentyPos+5)
            elif CurrentyPos > TargetYPos:
                element.place(y=CurrentyPos-5)
            elif CurrentyPos == TargetYPos:
  #              print("DOne", element)
                move_queue.pop(element)
    except Exception as e: pass #well, too bad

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

   # if TVS.getRoot() != None and appsLoaded == False:
   #     print(TVS.getRoot(), appsLoaded)
   #     appsLoaded = True
   #     aps.load_app(appsFolder / "grushStore.py", main_frame)

    if framesPassedToUpd >= 30:
        framesPassedToUpd = 0
        nav_bar.lift()
        #notif_bar.lift()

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
