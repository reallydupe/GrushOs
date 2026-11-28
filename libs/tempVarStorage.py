root = None

rw = None
rh = None

def SetRoot(rsoot):
    global root
    print("Set Root:", rsoot)
    root = rsoot

def getRoot():
    global root
    return root

def GetStuff():
    return rw, rh