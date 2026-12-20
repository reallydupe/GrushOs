import pywinstyles as pws
import customtkinter as ctk
import threading
from PIL import Image
from PIL import ImageGrab
import pathlib
import datetime
import libs.appSupport as aps
import libs.tempVarStorage as TVS 
import libs.notif_service as nServ
import os
import libs.injectWarning as injv
import json
import sys

ctk.set_appearance_mode("dark")

currentDir = pathlib.Path(__file__).parent

if getattr(sys, 'frozen', False): #pyinstaller'd then
    currentDir = pathlib.Path(sys.executable).resolve().parent

imgsFolder = currentDir / "imgs"
appsFolder = currentDir / "apps"

sysJson = currentDir / "sys_varibles.json"
#sys_varibles
AppDRoam = os.getenv('APPDATA')
AppDRoot = pathlib.Path(AppDRoam).parent
AppDLocal = AppDRoot / "Local"



storage_F = AppDLocal / "GrushOs"
os.makedirs(storage_F, exist_ok=True)

osConfG = storage_F / "osConfSys.json"
osConf = storage_F / "osConf.json"


loadedConf = {}

if osConf.exists():
    with open(osConf, "r", encoding="utf-8") as e:
        print("Config loaded")
        loadedConf = json.load(e)
else:
    print("[WARN] Config file not found, loading defaults")
    loadedConf["lscreen"] = True
    loadedConf["npopup"] = True
    with open(osConf, "w", encoding="utf-8") as e:
        loadedConf = json.dump(loadedConf, e)


ico_placeholder = imgsFolder / "placeholder_icon.png"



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
defaultBg = imgsFolder / "bg.png"

loaded_os_conf = {}
if not osConfG.exists():
    print('Os config BG is not existing, loading defaults')
    loaded_os_conf["currentBg"] = f"{defaultBg}"
    loaded_os_conf["christmasMode"] = False
    with open(osConfG, "w", encoding="utf-8") as e:
        json.dump(loaded_os_conf, e)
else:
    with open(osConfG, "r", encoding="utf-8") as e:
        loaded_os_conf = json.load(e)
    if not "christmasMode" in loaded_os_conf:
        loaded_os_conf["christmasMode"] = False
        with open(osConfG, "w", encoding="utf-8") as e:
            json.dump(loaded_os_conf, e)

bg = loaded_os_conf["currentBg"]

bgPil = Image.open(bg)

navbarImgs = [recentImg, homeImg, backImg, nPil]

used_res_x = 480 #480
used_res_y = 640 #640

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
    # Eeh, probably implement serial reading from smth like an arduino for physical stuff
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

#----------loading screen----------
logo = imgsFolder / "logo_white.png"

bootFrame = None
if loadedConf["lscreen"] == True:
    logo_size = 400
    pilll = Image.open(logo)
    ctkImg = ctk.CTkImage(dark_image=pilll, light_image=pilll, size=(logo_size, logo_size+50))

    bootFrame = ctk.CTkLabel(root, bg_color="black", fg_color="black", width=logo_size, height=logo_size+50, image=ctkImg, text="")
    bootFrame.place(x=50, y=50)
    bootFrame.lift()

    root.update()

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
custom app file format maybe?  (need to work out zip extraction, probably will be done in the future)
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
move_queueN = {}


blackScreenMode = False
currentOpacity = 1
fadeAnimStep = 0.1
framesPassedToUpd = 0
appsLoaded = False

IconSize = 50

isAppOpened = False

targetNotifY = 0
timeSinceLastTick = 0

notif_rem_q = {}
cachedClasses = []
def notifAdded(NotifId=None):
    global move_queueN
    global cachedClasses
    global notif_rem_q
    if NotifId != None and loadedConf["npopup"] == True:
        notif_data_c = nServ.GetDataById(NotifId)
        print("Notif added, id:", NotifId)
        print("data:", notif_data_c)

        if notif_data_c == None: return

        fromA = notif_data_c["app"]
        NConts = notif_data_c["data"]
        NTime = notif_data_c["time"]

   #     print("Formatted:")
   #     print("From:", fromA)
   #     print("Data:", NConts)
   #     print("Timestamp:", NTime)

        nwdth = used_res_x-100

        tr_col = "#000001"

        notif_frame = ctk.CTkFrame(root, width=nwdth, height=75, fg_color="white", bg_color="white", corner_radius=10, background_corner_colors=(tr_col, tr_col, tr_col, tr_col))
        notif_frame.place(x=50, y=-50)

        pws.set_opacity(notif_frame, color=tr_col)

        appIco = aps.GetAppIcon(fromA, cachedClasses)

        i_d = appIco["dark"]
        i_l = appIco["light"]

        IcoS = 25

        ctkImgb = ctk.CTkImage(light_image=Image.open(i_l), dark_image=Image.open(i_d), size=(IcoS, IcoS))

        appIcoL = ctk.CTkLabel(notif_frame, width=IcoS, height=IcoS, image=ctkImgb, text="")
        appIcoL.place(x=0, y=2.5)

        FromAppLbl = ctk.CTkLabel(notif_frame, width=100, height=15, text=fromA, text_color="black", anchor="nw")
        FromAppLbl.place(x=IcoS+5, y=5)

        TimeLbl = ctk.CTkLabel(notif_frame, height=15, text=NTime, text_color="black")
        TimeLbl.place(x=nwdth-50, y=5)

        Contents = ctk.CTkLabel(notif_frame, height=45, width=nwdth, text=NConts, text_color="black", font=("Arial", 15), anchor="nw")
        Contents.place(x=0, y=25)

        ylevel = 75-25

        def DismissNotif():
            if notif_frame in move_queueN:
                move_queueN.pop(notif_frame)
            if notif_frame in notif_rem_q:
                notif_rem_q.pop(notif_frame)

            notif_frame.destroy()

        def openNotif():
            aps.OpenApp(fromA, None, cachedClasses)
            DismissNotif()
        

        dismissBtn = ctk.CTkButton(notif_frame, height=10, width=(nwdth/2)-10, text="dismiss", command=DismissNotif)
        dismissBtn.place(x=5, y=ylevel)

        openBtn = ctk.CTkButton(notif_frame, height=10, width=(nwdth/2)-10, text="open", command=openNotif)
        openBtn.place(x=((nwdth/2)+7), y=ylevel)

        notif_rem_q[notif_frame] = 0

        move_queueN[notif_frame] = 10

        notif_frame.lift()



    nServ.cleanDrawer(notif_bar, [None])
    nServ.loadNotificationIcons(notif_bar, 8, cachedClasses)

def notifRemoved(unused=None):
    nServ.cleanDrawer(notif_bar, [None])
    nServ.loadNotificationIcons(notif_bar, 8, cachedClasses)


def AppActReg():
    global isAppOpened
    print("App Opened")
    isAppOpened = True
#    notifAdded()
    


def loadApps():
    global cachedClasses
    indx = 0
    for entry in os.scandir(appsFolder):
        if entry.is_file():
            print(entry.path)
            cachedClasses = aps.load_app(entry.path, main_frame, False, indx, notif_height+15, AppActReg)
            indx += 1
        elif entry.is_dir():
            contents = os.scandir(entry)
            for i in contents:
                if i.is_file() and i.name == "main.py":
                    cachedClasses = aps.load_app(i.path, main_frame, False, indx, notif_height+15, AppActReg)


loadApps()

excptBtn = None
notifDrawer = None
drawer_stat = False
clrNotif = None

def close_drawer():
    global move_queue
    global notifDrawer
    global excptBtn
    global drawer_stat
    global clrNotif

    nServ.cleanDrawer(notifDrawer, [excptBtn, clrNotif])
    move_queue[notifDrawer]=-used_res_y-20
    
    drawer_stat = False
    print(move_queue)

prevNotifCache = nServ.GetNotifications()

def clean_dr():
    global prevNotifCache
   # prevNotifCache = {}
    nServ.ClearNotifications()
    notifRemoved()
    close_drawer()

def drawer_Open():
    global clrNotif
    global excptBtn
    global notifDrawer
    global drawer_stat
    if drawer_stat == True: return
    if notifDrawer == None: notifDrawer = ctk.CTkScrollableFrame(root, width=used_res_x-30, height=used_res_y, fg_color="white")
    if excptBtn == None: excptBtn=ctk.CTkButton(notifDrawer, text="Close", command=close_drawer)
    if clrNotif == None: clrNotif=ctk.CTkButton(notifDrawer, text="Clear", command=clean_dr)
    excptBtn.pack(anchor="w", padx=(25, 0), pady=(10, 0))
    clrNotif.pack(anchor="w", padx=(25, 0), pady=(10, 0))
    pws.set_opacity(notifDrawer._parent_frame, value=0.7)
    notifDrawer.place(x=15, y=-used_res_y)

    nServ.loadNotificationsDrawer(notifDrawer, cachedClasses, 10)

    move_queue[notifDrawer]=0

    
    drawer_stat = True

def backActivity():
    print(cachedClasses)
    aps.Back(cachedClasses)

screen_dir = currentDir / "screenshots"

def screen():
    global screen_dir
    os.makedirs(screen_dir, exist_ok=True)

    root.update_idletasks()
    root.update()

    x = root.winfo_rootx()
    y = root.winfo_rooty()
    w = root.winfo_width()
    h = root.winfo_height()

    img = ImageGrab.grab(bbox=(x, y, x + w, y + h))

    filename = datetime.datetime.now().strftime("screenshot_%Y%m%d_%H%M%S.png")
    path = os.path.join(screen_dir, filename)
    img.save(path)
    nServ.AddNotification("Screenshot taken", "System UI")
    print("taken")

boundFuncsByIndx = {  #[recentImg, homeImg, backImg, notifButton]
    1: screen,
    2: appClose,
    3: backActivity,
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



#nServ.bindNotifAdded(notifAdded)
#nServ.bindNotifRemoved(notifRemoved)

if bootFrame != None:
    bootFrame.destroy()



def compareTable(table1, table2):
    if len(table1) != len(table2):
        return True
    else:
        for i in table1:
            if not i in table2:
                return True
            else:
                tb2Conts = table2[i]
                tb1Conts = table1[i]

                for i in tb1Conts:
                    if not i in tb2Conts: return True
                    if tb1Conts[i] != tb2Conts[i]: return True

    return False

notif_pop_ticks = 250 

def countFiles():
    indx = 0
    for entry in os.scandir(appsFolder):
        if entry.is_file():
            indx += 1
    return indx

import random

currentBgCache = loaded_os_conf["currentBg"]
isChr = loaded_os_conf["christmasMode"]

#

def createFlakeRn(height=250, size=5):
    posX = random.randint(0, used_res_x)
    posY = -random.randint(0, height)

    trClr = "#000001"
    snowFlake = ctk.CTkFrame(root, width=size, height=size, fg_color="white", bg_color=trClr, corner_radius=100, background_corner_colors=(trClr, trClr, trClr, trClr))
    snowFlake.place(x=posX, y=posY)
    pws.set_opacity(snowFlake, color=trClr)

    return snowFlake

def load_snow(maxAmount=25, height=250, size=5, created_snf = []): # def = 5
    for i in range(maxAmount):
        posX = random.randint(0, used_res_x)
        posY = -random.randint(0, height)

        trClr = "#000001"
        snowFlake = ctk.CTkFrame(root, width=size, height=size, fg_color="white", bg_color=trClr, corner_radius=100, background_corner_colors=(trClr, trClr, trClr, trClr))
        snowFlake.place(x=posX, y=posY)
        pws.set_opacity(snowFlake, color=trClr)
        created_snf.append(snowFlake)
    return created_snf

snowFl = None
if isChr:
    snowFl = load_snow(height=used_res_y+(used_res_y//2))

app_cnt = countFiles()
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
    global prevNotifCache
    global move_queueN
    global notif_rem_q
    global notif_pop_ticks
    global currentBgCache
    global app_cnt
    global isChr
    global snowFl

    #osConf
    timeSinceLastTick += 1
   # pws.set_opacity(main_frame, currentOpacity)

    if timeSinceLastTick % 2 == 0:  #updates at ~30 fps
        if isChr == True and snowFl != None:
            for i in snowFl:
                if i == None: continue
                plinf = i.place_info()
                #plx = int(plinf.get("x"))
                ply = int(plinf.get("y"))

                if ply > used_res_y:
                    snowFl.remove(i)
                    i.destroy()
                    f = createFlakeRn()
                    snowFl.append(f)
                else:
                    i.place(y=ply+random.randint(1, 5))
        elif snowFl != None:
            for i in snowFl:
                i.destroy()
            snowFl = []

    if timeSinceLastTick >= 25:

        cf = countFiles()
        if app_cnt != cf:
            for i in main_frame.winfo_children():
               if hasattr(i, "appIco") and i.appIco == True:
                    i.destroy()
               print(i)
            loadApps()
            app_cnt = cf
        with open(osConfG, "r", encoding="utf-8") as e:
            loadedTB = json.load(e)
          #  print("lllllllddddd", loadedTB)
            if loadedTB["currentBg"] != currentBgCache and loadedTB["currentBg"] != None:
                currentBgCache = loadedTB["currentBg"]

                pilOpen = Image.open(currentBgCache)
                newBgCtk = ctk.CTkImage(light_image=pilOpen, dark_image=pilOpen, size=(used_res_x, used_res_y))
                bgFrame.configure(image=newBgCtk)
          #  if loadedTB["christmasMode"] != isChr and loadedTB["christmasMode"] != None:
          #      isChr = loadedTB["christmasMode"]
          #      if isChr == True:
          #          print("toggle")
          #          snowFl = load_snow(height=used_res_y+(used_res_y//2))
          #  else:
          #      print(loadedTB["christmasMode"])
          # buggy
                
            #currentBgCache

      #  print("a")
        currentInfo = nServ.GetNotifications()
      #  print(currentInfo)
        if compareTable(currentInfo, prevNotifCache):
#            print("Notification status changed:\n\n", currentInfo, "\n\n", prevNotifCache)
            l1 = len(currentInfo)
            l2 = len(prevNotifCache)

            print(l1, l2)

            if l1 > l2:
#                print("Added")
                #probably a new notification got added
                adddedNotifIds = []
                for i in currentInfo:
                    if not i in prevNotifCache:
                        adddedNotifIds.append(i)

                print("ids:", adddedNotifIds)

                for i in adddedNotifIds:
                    notifAdded(i)
            elif l1 < l2:
#                print("removed")
                #something got deleted then
                notifRemoved()
            prevNotifCache = currentInfo
        timeSinceLastTick = 0

    for i in notif_rem_q:
        num = notif_rem_q[i]
        if num > notif_pop_ticks:
            if i != None: i.destroy()
        else:
            notif_rem_q[i] = num + 1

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

    try:
        for element in move_queueN:
            plinf = element.place_info()
            TargetYPos = move_queueN[element]
            CurrentyPos = int(plinf.get("y"))

            if CurrentyPos < TargetYPos:
                element.place(y=CurrentyPos+5)
            elif CurrentyPos > TargetYPos:
                element.place(y=CurrentyPos-5)
            elif CurrentyPos == TargetYPos:
                move_queueN.pop(element)
    except Exception as e: pass #well, too bad
    
    if isAppOpened == True:
        targetNotifY = -100
    else:
        targetNotifY = 0

    plcInf = notif_bar.place_info()
    plcY = int(plcInf.get("y"))

    if plcY < targetNotifY:
        notif_bar.place(y=plcY+1)
    elif plcY > targetNotifY:
        notif_bar.place(y=plcY-1)

    if len(cachedClasses) > 0 and cachedClasses != None:  aps.updatetick(cachedClasses)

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
