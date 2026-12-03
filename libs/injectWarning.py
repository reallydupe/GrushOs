import customtkinter as ctk


def ww(stringy, maxCharsPerLine=53):
    print("going", stringy)
    final = ""
    indexC = 0
    for i in stringy:
        indexC += 1
        final = final + i
     #   print("goiing w", i, indexC)
        if indexC == maxCharsPerLine:
            print("newline!")
            indexC = 0
            final = final + "\n"
    return final

def warn(title, contents, res, callback=None, oneBtn=True):
    wx, wy = res
    wdth = wx-100
    hg = 250
    mainF = ctk.CTkFrame(None, width=wdth, height=hg)
    mainF.place(x=(wx/2)-wdth/2, y=(wy/2)-(hg/2))

    TTLabel = ctk.CTkLabel(mainF, width=wdth, height=25, text=title)
    TTLabel.place(x=0, y=0)

    sep = ctk.CTkFrame(mainF, fg_color="white", bg_color="white", width=wdth, height=1)
    sep.place(x=0, y=25)

    conts = ctk.CTkLabel(mainF, text=ww(contents), width=wdth, height=hg-1-25-20, anchor="nw")
    conts.place(x=0, y=26)

    def onThing1():
        mainF.destroy()
        if callback != None: callback(True)

    def OnthingY():
        mainF.destroy()
        if callback != None: callback(True)

    def OnthingN():
        mainF.destroy()
        if callable != None: callback(False)

    if oneBtn == True:
        confBtn = ctk.CTkButton(mainF, width=(wdth/2)-10, height=20, text="Okay", command=onThing1)
        confBtn.place(x=5, y=hg-23)
    elif oneBtn == False:
        confBtnY = ctk.CTkButton(mainF, width=(wdth/2)-10, height=20, text="Okay", command=OnthingY)
        confBtnY.place(x=5, y=hg-23)

        confBtnN = ctk.CTkButton(mainF, width=(wdth/2)-10, height=20, text="Cancel", command=OnthingN)
        confBtnN.place(x=(wdth/2)+5, y=hg-23)

        
