#Python Modules
from email import message
import tkinter

#Developer Defined Modules
import guiObjects_Alpha

#mousePos : [eventFlag(0), currentX(1), currentY(2), clickedFlag(3), releasedFlag(4), lastClickedX(5), lastClickedY(6), lastClickedButton(7), lastReleasedX(8), lastReleasedY(9), lastReleasedButton(10), wheelMoved[11]]
mouseStat = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
#keyStat : [keyEventFlag(0), lastClickedKeyCode(1), lastClickedKey(2), shiftClicked(3)]
keyStat = [0, 0, '', 0]

# CLASS DEIFNITION --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
class manager_GUI:
    def __init__(self):
        self.window = tkinter.Tk()
        self.canvas = tkinter.Canvas(self.window, width = 2560, height = 1440, bg = "white", bd = 2)
        self.text = tkinter.Text(self.window)
        self.window.title("ATM_GAMMA") #Window Title
        self.window.geometry("2560x1440+100+100") #Window size setting, 1920x1080
        self.window.resizable(False,False) #Disable window resizing
        self.window.attributes("-fullscreen", True) #Set the window to start as fullscreen mode
        self.window.bind("<F11>", lambda event: self.window.attributes("-fullscreen", not self.window.attributes("-fullscreen"))) #Enables F11 Key to go to and escape from fullScreen]
        bindKeys(self.window)
        self.pageNav = 0
        self.pages = []
        self.dev = 0
        self.devMode = True
        setupPages(self)
        loadPage(self, 0)

    def process(self, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
        updateData(self, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl)
        updateGraphics(self)
# CLASS DEIFNITION END ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# MAIN FUNCTIONS ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def updateData(self, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
    messageInterpreter(self, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl)
    activationCallReader(self, self.pages[self.pageNav].updatePage(mouseStat, keyStat), ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl)

    #Mouse Status Flag Initialization
    mouseStat[0] = 0  #Reset - Mouse Event Flag
    mouseStat[3] = 0  #Reset - Clicked Flag
    mouseStat[4] = 0  #Reset - Released Flag
    mouseStat[11] = 0 #Reset - Mouse Wheel [-1: Rolled Down, 0: Default, 1: Rolled Up]
    #Keyboard Status Flag Initialization
    keyStat[0] = 0  #Reset - Keyboard Event Flag

def updateGraphics(self):
    self.pages[self.pageNav].drawPage(self.canvas)

    if self.devMode == True:
        self.canvas.delete(self.dev)
        self.dev = self.canvas.create_text(1280,20, text = "[Mouse]X" + str(mouseStat[1]) + "Y" + str(mouseStat[2]) + "  [LC]X" + str(mouseStat[5]) + "Y" + str(mouseStat[6]) + "'" + str(mouseStat[7]) + "'" + "  [LR]X" + str(mouseStat[8]) + "Y" + str(mouseStat[9]) + "'" + str(mouseStat[10]) + "'\n"
                                           + str(keyStat),
                                           fill = "green")
    
    self.canvas.pack()

def setupPages(self):
    pageNames = ["DASHBOARD", "PROGRAM", "BINANCE API", "DATA", "TOOLS", "TRADE", "EMPTY PAGE 1", "EMPTY PAGE 2", "EMPTY PAGE 3", "EMPTY PAGE 4", "EMPTY PAGE 5", "EMPTY PAGE 6", "DEVELOPER"]

    #PAGE 0 - START PAGE ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 0
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_text_typeA(880, 420, 800, 400, "AUTO TRADE MACHINE", fontSize = 36, boxColor = ("", "")))
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_text_typeA(880, 900, 800, 90, "ENTER PASSWORD BELOW", boxColor = ("", "")))
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_textInputBox_typeA(880, 1000, 800, 30))
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_button_typeA(880, 1035, 800, 40, "ENTER", activationCallID = 1))
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_text_typeA(880, 1080, 800, 40, "", boxColor = ("", "")))

    #PAGE 1 - DEVELOPER TEST PAGE ---------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 1
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 1001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 1002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 1003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 1004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 1005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 1006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 1007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 1008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 1009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 1010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 1011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 1012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 1013))
    self.pages[pageNumTemp].objects[1][12].status = 3

        #LAYER 3 - OBJECT 0
    self.pages[pageNumTemp].addObject(3, guiObjects_Alpha.guiO_rectangle(10, 110, 100, 100, "red", "black"))
        #LAYER 2 - OBJECT 0
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_rectangle(50, 110, 100, 100, "blue", "black"))
        #LAYER 2 - OBJECT 1
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_line(10, 160, 140, 0, width = 2))
        #LAYER 2 - OBJECT 2
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_text_typeA(200, 110, 200, 100, "TESTTEXT", boxColor = ("green", "black")))
        #LAYER 2 - OBJECT 3
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_indicator_binary_typeA(410, 110, 30, True))
        #LAYER 2 - OBJECT 4
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_indicator_binary_typeA(410, 150, 30, False))
        #LAYER 2 - OBJECT 5
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_button_typeA(450, 110, 100, 100, "A", activationCallID = 1101))
        #LAYER 2 - OBJECT 6
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_button_typeA(560, 110, 100, 100, "B"))
    self.pages[pageNumTemp].objects[2][6].status = 3
        #LAYER 2 - OBJECT 7
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_button_typeA(670, 110, 100, 100, "C"))
    self.pages[pageNumTemp].objects[2][7].status = 4
        #LAYER 2 - OBJECT 8
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_switch_binary_typeA(800, 110, 50, 30, colors = ("lightgreen", "salmon")))
        #LAYER 2 - OBJECT 9
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_slider_typeA(10, 250, 500, 30, horizontal = True, activationCallID = 1102))
        #LAYER 2 - OBJECT 10
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_gaugeBar_typeA(10, 290, 500, 30, value = self.pages[1].objects[2][9].value, horizontal = True))
        #LAYER 2 - OBJECT 11
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_slider_typeA(10, 330, 30, 500, horizontal = False, activationCallID = 1103))
        #LAYER 2 - OBJECT 12
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_gaugeBar_typeA(50, 330, 30, 500, value = self.pages[1].objects[2][11].value, horizontal = False))
        #LAYER 2 - OBJECT 13
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_textInputBox_typeA(880, 110, 1000, 30, activationCallID = 1104))
        #LAYER 2 - OBJECT 14
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_text_typeA(880, 150, 1000, 30, self.pages[1].objects[2][13].textInfo[0]))
        #LAYER 2 - OBJECT 15
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_ImageBox_typeA(800, 200, 1000, 500))

    #PAGE 2 - DASHBOARD -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 2
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 2001))
    self.pages[pageNumTemp].objects[1][0].status = 3
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 2002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 2003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 2004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 2005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 2006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 2007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 2008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 2009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 2010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 2011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 2012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 2013))

    #PAGE 3 - PROGRAM ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 3
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 3001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 3002))
    self.pages[pageNumTemp].objects[1][1].status = 3
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 3003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 3004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 3005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 3006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 3007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 3008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 3009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 3010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 3011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 3012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 3013))

        #LAYER 2 - OBJECT 0
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_switch_binary_typeA(10, 80, 70, 30, switchStatus = self.devMode, activationCallID = 3100))
        #LAYER 2 - OBJECT 1
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_text_typeA(90, 80, 200, 30, text = "SHOW I/O DATA", boxColor = ("lightgrey", "")))

    #PAGE 4 - BINANCE API -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 4
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 4001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 4002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 4003))
    self.pages[pageNumTemp].objects[1][2].status = 3
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 4004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 4005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 4006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 4007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 4008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 4009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 4010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 4011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 4012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 4013))

        #LAYER 3 - OBJECT 0
    self.pages[pageNumTemp].addObject(2, guiObjects_Alpha.guiO_button_typeA(10, 80, 70, 30, activationCallID = 4100))

    #PAGE 5 - DATA ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 5
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 5001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 5002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 5003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 5004))
    self.pages[pageNumTemp].objects[1][3].status = 3
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 5005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 5006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 5007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 5008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 5009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 5010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 5011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 5012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 5013))

    #PAGE 6 - ANALYSIS -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 6
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 6001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 6002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 6003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 6004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 6005))
    self.pages[pageNumTemp].objects[1][4].status = 3
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 6006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 6007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 6008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 6009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 6010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 6011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 6012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 6013))

    #PAGE 7 - TRADE -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 7
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 7001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 7002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 7003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 7004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 7005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 7006))
    self.pages[pageNumTemp].objects[1][5].status = 3
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 7007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 7008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 7009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 7010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 7011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 7012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 7013))

    #PAGE 8 - EMPTY PAGE 1 -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 8
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 8001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 8002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 8003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 8004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 8005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 8006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 8007))
    self.pages[pageNumTemp].objects[1][6].status = 3
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 8008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 8009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 8010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 8011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 8012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 8013))

    #PAGE 9 - EMPTY PAGE 2 -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 9
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 9001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 9002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 9003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 9004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 9005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 9006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 9007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 9008))
    self.pages[pageNumTemp].objects[1][7].status = 3
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 9009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 9010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 9011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 9012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 9013))

    #PAGE 10 - EMPTY PAGE 3 -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 10
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 10001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 10002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 10003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 10004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 10005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 10006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 10007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 10008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 10009))
    self.pages[pageNumTemp].objects[1][8].status = 3
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 10010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 10011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 10012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 10013))

    #PAGE 11 - EMPTY PAGE 4 -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 11
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 11001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 11002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 11003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 11004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 11005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 11006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 11007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 11008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 11009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 11010))
    self.pages[pageNumTemp].objects[1][9].status = 3
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 11011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 11012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 11013))

    #PAGE 12 - EMPTY PAGE 5 -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 12
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 12001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 12002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 12003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 12004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 12005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 12006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 12007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 12008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 12009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 12010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 12011))
    self.pages[pageNumTemp].objects[1][10].status = 3
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 12012))
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 12013))

    #PAGE 13 - EMPTY PAGE 6 -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    self.pages.append(guiObjects_Alpha.guiO_Page())
    pageNumTemp = 13
        #LAYER 0 - OBJECT 0
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 5, 2550, 65, color = "whitesmoke", outline = ""))
        #LAYER 0 - OBJECT 1
    self.pages[pageNumTemp].addObject(0, guiObjects_Alpha.guiO_rectangle(5, 75, 2550, 1365, color = "whitesmoke", outline = ""))
        #LAYER 1 - OBJECT 0
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1030, 10, 500, 50, pageNames[0],  activationCallID = 13001))
        #LAYER 1 - OBJECT 1
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(10,   10, 160, 50, pageNames[1],  activationCallID = 13002))
        #LAYER 1 - OBJECT 2
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(180,  10, 160, 50, pageNames[2],  activationCallID = 13003))
        #LAYER 1 - OBJECT 3
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(350,  10, 160, 50, pageNames[3],  activationCallID = 13004))
        #LAYER 1 - OBJECT 4
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(520,  10, 160, 50, pageNames[4],  activationCallID = 13005))
        #LAYER 1 - OBJECT 5
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(690,  10, 160, 50, pageNames[5],  activationCallID = 13006))
        #LAYER 1 - OBJECT 6
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(860,  10, 160, 50, pageNames[6],  activationCallID = 13007))
        #LAYER 1 - OBJECT 7
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1540, 10, 160, 50, pageNames[7],  activationCallID = 13008))
        #LAYER 1 - OBJECT 8
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1710, 10, 160, 50, pageNames[8],  activationCallID = 13009))
        #LAYER 1 - OBJECT 9
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(1880, 10, 160, 50, pageNames[9],  activationCallID = 13010))
        #LAYER 1 - OBJECT 10
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2050, 10, 160, 50, pageNames[10], activationCallID = 13011))
        #LAYER 1 - OBJECT 11
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2220, 10, 160, 50, pageNames[11], activationCallID = 13012))
    self.pages[pageNumTemp].objects[1][11].status = 3
        #LAYER 1 - OBJECT 12
    self.pages[pageNumTemp].addObject(1, guiObjects_Alpha.guiO_button_typeA(2390, 10, 160, 50, pageNames[12], activationCallID = 13013))










# MAIN FUNCTIONS END ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# AUXILLARY FUNCTIONS -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def activationCallReader(self, activationCallBuffer, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
    if len(activationCallBuffer) > 0:
        #print("\nDATA LINKER: READING ACTIVATION CALL BUFFER\n" + "   BUFFER CONTENTS: " + str(activationCallBuffer))
        for i in range (len(activationCallBuffer)):
            #PAGE 0 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            if activationCallBuffer[i] == 1:
                ipcl_t_UserControl.append("ENTERED-PASSWORD")
                ipcl_t_UserControl.append(self.pages[0].objects[0][2].textInfo[0])
                ipcl_t_UserControl[0] = True
                self.pages[0].objects[0][2].textInfo[0] = ""
                self.pages[0].objects[0][2].gFlag = True
            #PAGE 1 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 1001: loadPage(self, 2)
            elif activationCallBuffer[i] == 1002: loadPage(self, 3)
            elif activationCallBuffer[i] == 1003: loadPage(self, 4)
            elif activationCallBuffer[i] == 1004: loadPage(self, 5)
            elif activationCallBuffer[i] == 1005: loadPage(self, 6)
            elif activationCallBuffer[i] == 1006: loadPage(self, 7)
            elif activationCallBuffer[i] == 1007: loadPage(self, 8)
            elif activationCallBuffer[i] == 1008: loadPage(self, 9)
            elif activationCallBuffer[i] == 1009: loadPage(self, 10)
            elif activationCallBuffer[i] == 1010: loadPage(self, 11)
            elif activationCallBuffer[i] == 1011: loadPage(self, 12)
            elif activationCallBuffer[i] == 1012: loadPage(self, 13)
            elif activationCallBuffer[i] == 1013: loadPage(self, 1)
            elif activationCallBuffer[i] == 1101:
                ipcl_t_UserControl.append("A")
                ipcl_t_UserControl[0] = True
            elif activationCallBuffer[i] == 1102:
                self.pages[1].objects[2][10].value = self.pages[1].objects[2][9].value
                self.pages[1].objects[2][10].gFlag = True
            elif activationCallBuffer[i] == 1103:
                self.pages[1].objects[2][12].value = self.pages[1].objects[2][11].value
                self.pages[1].objects[2][12].gFlag = True
            elif activationCallBuffer[i] == 1104:
                self.pages[1].objects[2][14].textInfo[0] = self.pages[1].objects[2][13].textInfo[0]
                self.pages[1].objects[2][14].gFlag = True
            #PAGE 2 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 2001: loadPage(self, 2)
            elif activationCallBuffer[i] == 2002: loadPage(self, 3)
            elif activationCallBuffer[i] == 2003: loadPage(self, 4)
            elif activationCallBuffer[i] == 2004: loadPage(self, 5)
            elif activationCallBuffer[i] == 2005: loadPage(self, 6)
            elif activationCallBuffer[i] == 2006: loadPage(self, 7)
            elif activationCallBuffer[i] == 2007: loadPage(self, 8)
            elif activationCallBuffer[i] == 2008: loadPage(self, 9)
            elif activationCallBuffer[i] == 2009: loadPage(self, 10)
            elif activationCallBuffer[i] == 2010: loadPage(self, 11)
            elif activationCallBuffer[i] == 2011: loadPage(self, 12)
            elif activationCallBuffer[i] == 2012: loadPage(self, 13)
            elif activationCallBuffer[i] == 2013: loadPage(self, 1)
            #PAGE 3 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 3001: loadPage(self, 2)
            elif activationCallBuffer[i] == 3002: loadPage(self, 3)
            elif activationCallBuffer[i] == 3003: loadPage(self, 4)
            elif activationCallBuffer[i] == 3004: loadPage(self, 5)
            elif activationCallBuffer[i] == 3005: loadPage(self, 6)
            elif activationCallBuffer[i] == 3006: loadPage(self, 7)
            elif activationCallBuffer[i] == 3007: loadPage(self, 8)
            elif activationCallBuffer[i] == 3008: loadPage(self, 9)
            elif activationCallBuffer[i] == 3009: loadPage(self, 10)
            elif activationCallBuffer[i] == 3010: loadPage(self, 11)
            elif activationCallBuffer[i] == 3011: loadPage(self, 12)
            elif activationCallBuffer[i] == 3012: loadPage(self, 13)
            elif activationCallBuffer[i] == 3013: loadPage(self, 1)
            elif activationCallBuffer[i] == 3100:
                self.devMode = self.pages[3].objects[2][0].switchStatus
                self.pages[3].objects[0][0].gFlag = True
                self.pages[3].objects[1][0].gFlag = True
                self.pages[3].objects[1][1].gFlag = True
                self.pages[3].objects[1][2].gFlag = True
                self.pages[3].objects[1][3].gFlag = True
                self.pages[3].objects[1][4].gFlag = True
                self.pages[3].objects[1][5].gFlag = True
                self.pages[3].objects[1][6].gFlag = True
                self.pages[3].objects[1][7].gFlag = True
                self.pages[3].objects[1][8].gFlag = True
                self.pages[3].objects[1][9].gFlag = True
                self.pages[3].objects[1][10].gFlag = True
                self.pages[3].objects[1][11].gFlag = True
                self.pages[3].objects[1][12].gFlag = True
            #PAGE 4 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 4001: loadPage(self, 2)
            elif activationCallBuffer[i] == 4002: loadPage(self, 3)
            elif activationCallBuffer[i] == 4003: loadPage(self, 4)
            elif activationCallBuffer[i] == 4004: loadPage(self, 5)
            elif activationCallBuffer[i] == 4005: loadPage(self, 6)
            elif activationCallBuffer[i] == 4006: loadPage(self, 7)
            elif activationCallBuffer[i] == 4007: loadPage(self, 8)
            elif activationCallBuffer[i] == 4008: loadPage(self, 9)
            elif activationCallBuffer[i] == 4009: loadPage(self, 10)
            elif activationCallBuffer[i] == 4010: loadPage(self, 11)
            elif activationCallBuffer[i] == 4011: loadPage(self, 12)
            elif activationCallBuffer[i] == 4012: loadPage(self, 13)
            elif activationCallBuffer[i] == 4013: loadPage(self, 1)
            elif activationCallBuffer[i] == 4100:
                ipcl_t_BinanceAPI.append("READP")
                ipcl_t_BinanceAPI[0] = True
            #PAGE 5 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 5001: loadPage(self, 2)
            elif activationCallBuffer[i] == 5002: loadPage(self, 3)
            elif activationCallBuffer[i] == 5003: loadPage(self, 4)
            elif activationCallBuffer[i] == 5004: loadPage(self, 5)
            elif activationCallBuffer[i] == 5005: loadPage(self, 6)
            elif activationCallBuffer[i] == 5006: loadPage(self, 7)
            elif activationCallBuffer[i] == 5007: loadPage(self, 8)
            elif activationCallBuffer[i] == 5008: loadPage(self, 9)
            elif activationCallBuffer[i] == 5009: loadPage(self, 10)
            elif activationCallBuffer[i] == 5010: loadPage(self, 11)
            elif activationCallBuffer[i] == 5011: loadPage(self, 12)
            elif activationCallBuffer[i] == 5012: loadPage(self, 13)
            elif activationCallBuffer[i] == 5013: loadPage(self, 1)
            #PAGE 6 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 6001: loadPage(self, 2)
            elif activationCallBuffer[i] == 6002: loadPage(self, 3)
            elif activationCallBuffer[i] == 6003: loadPage(self, 4)
            elif activationCallBuffer[i] == 6004: loadPage(self, 5)
            elif activationCallBuffer[i] == 6005: loadPage(self, 6)
            elif activationCallBuffer[i] == 6006: loadPage(self, 7)
            elif activationCallBuffer[i] == 6007: loadPage(self, 8)
            elif activationCallBuffer[i] == 6008: loadPage(self, 9)
            elif activationCallBuffer[i] == 6009: loadPage(self, 10)
            elif activationCallBuffer[i] == 6010: loadPage(self, 11)
            elif activationCallBuffer[i] == 6011: loadPage(self, 12)
            elif activationCallBuffer[i] == 6012: loadPage(self, 13)
            elif activationCallBuffer[i] == 6013: loadPage(self, 1)
            #PAGE 7 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 7001: loadPage(self, 2)
            elif activationCallBuffer[i] == 7002: loadPage(self, 3)
            elif activationCallBuffer[i] == 7003: loadPage(self, 4)
            elif activationCallBuffer[i] == 7004: loadPage(self, 5)
            elif activationCallBuffer[i] == 7005: loadPage(self, 6)
            elif activationCallBuffer[i] == 7006: loadPage(self, 7)
            elif activationCallBuffer[i] == 7007: loadPage(self, 8)
            elif activationCallBuffer[i] == 7008: loadPage(self, 9)
            elif activationCallBuffer[i] == 7009: loadPage(self, 10)
            elif activationCallBuffer[i] == 7010: loadPage(self, 11)
            elif activationCallBuffer[i] == 7011: loadPage(self, 12)
            elif activationCallBuffer[i] == 7012: loadPage(self, 13)
            elif activationCallBuffer[i] == 7013: loadPage(self, 1)
            #PAGE 8 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 8001: loadPage(self, 2)
            elif activationCallBuffer[i] == 8002: loadPage(self, 3)
            elif activationCallBuffer[i] == 8003: loadPage(self, 4)
            elif activationCallBuffer[i] == 8004: loadPage(self, 5)
            elif activationCallBuffer[i] == 8005: loadPage(self, 6)
            elif activationCallBuffer[i] == 8006: loadPage(self, 7)
            elif activationCallBuffer[i] == 8007: loadPage(self, 8)
            elif activationCallBuffer[i] == 8008: loadPage(self, 9)
            elif activationCallBuffer[i] == 8009: loadPage(self, 10)
            elif activationCallBuffer[i] == 8010: loadPage(self, 11)
            elif activationCallBuffer[i] == 8011: loadPage(self, 12)
            elif activationCallBuffer[i] == 8012: loadPage(self, 13)
            elif activationCallBuffer[i] == 8013: loadPage(self, 1)
            #PAGE 9 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 9001: loadPage(self, 2)
            elif activationCallBuffer[i] == 9002: loadPage(self, 3)
            elif activationCallBuffer[i] == 9003: loadPage(self, 4)
            elif activationCallBuffer[i] == 9004: loadPage(self, 5)
            elif activationCallBuffer[i] == 9005: loadPage(self, 6)
            elif activationCallBuffer[i] == 9006: loadPage(self, 7)
            elif activationCallBuffer[i] == 9007: loadPage(self, 8)
            elif activationCallBuffer[i] == 9008: loadPage(self, 9)
            elif activationCallBuffer[i] == 9009: loadPage(self, 10)
            elif activationCallBuffer[i] == 9010: loadPage(self, 11)
            elif activationCallBuffer[i] == 9011: loadPage(self, 12)
            elif activationCallBuffer[i] == 9012: loadPage(self, 13)
            elif activationCallBuffer[i] == 9013: loadPage(self, 1)
            #PAGE 10 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 10001: loadPage(self, 2)
            elif activationCallBuffer[i] == 10002: loadPage(self, 3)
            elif activationCallBuffer[i] == 10003: loadPage(self, 4)
            elif activationCallBuffer[i] == 10004: loadPage(self, 5)
            elif activationCallBuffer[i] == 10005: loadPage(self, 6)
            elif activationCallBuffer[i] == 10006: loadPage(self, 7)
            elif activationCallBuffer[i] == 10007: loadPage(self, 8)
            elif activationCallBuffer[i] == 10008: loadPage(self, 9)
            elif activationCallBuffer[i] == 10009: loadPage(self, 10)
            elif activationCallBuffer[i] == 10010: loadPage(self, 11)
            elif activationCallBuffer[i] == 10011: loadPage(self, 12)
            elif activationCallBuffer[i] == 10012: loadPage(self, 13)
            elif activationCallBuffer[i] == 10013: loadPage(self, 1)
            #PAGE 11 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 11001: loadPage(self, 2)
            elif activationCallBuffer[i] == 11002: loadPage(self, 3)
            elif activationCallBuffer[i] == 11003: loadPage(self, 4)
            elif activationCallBuffer[i] == 11004: loadPage(self, 5)
            elif activationCallBuffer[i] == 11005: loadPage(self, 6)
            elif activationCallBuffer[i] == 11006: loadPage(self, 7)
            elif activationCallBuffer[i] == 11007: loadPage(self, 8)
            elif activationCallBuffer[i] == 11008: loadPage(self, 9)
            elif activationCallBuffer[i] == 11009: loadPage(self, 10)
            elif activationCallBuffer[i] == 11010: loadPage(self, 11)
            elif activationCallBuffer[i] == 11011: loadPage(self, 12)
            elif activationCallBuffer[i] == 11012: loadPage(self, 13)
            elif activationCallBuffer[i] == 11013: loadPage(self, 1)
            #PAGE 12 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 12001: loadPage(self, 2)
            elif activationCallBuffer[i] == 12002: loadPage(self, 3)
            elif activationCallBuffer[i] == 12003: loadPage(self, 4)
            elif activationCallBuffer[i] == 12004: loadPage(self, 5)
            elif activationCallBuffer[i] == 12005: loadPage(self, 6)
            elif activationCallBuffer[i] == 12006: loadPage(self, 7)
            elif activationCallBuffer[i] == 12007: loadPage(self, 8)
            elif activationCallBuffer[i] == 12008: loadPage(self, 9)
            elif activationCallBuffer[i] == 12009: loadPage(self, 10)
            elif activationCallBuffer[i] == 12010: loadPage(self, 11)
            elif activationCallBuffer[i] == 12011: loadPage(self, 12)
            elif activationCallBuffer[i] == 12012: loadPage(self, 13)
            elif activationCallBuffer[i] == 12013: loadPage(self, 1)
            #PAGE 13 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
            elif activationCallBuffer[i] == 13001: loadPage(self, 2)
            elif activationCallBuffer[i] == 13002: loadPage(self, 3)
            elif activationCallBuffer[i] == 13003: loadPage(self, 4)
            elif activationCallBuffer[i] == 13004: loadPage(self, 5)
            elif activationCallBuffer[i] == 13005: loadPage(self, 6)
            elif activationCallBuffer[i] == 13006: loadPage(self, 7)
            elif activationCallBuffer[i] == 13007: loadPage(self, 8)
            elif activationCallBuffer[i] == 13008: loadPage(self, 9)
            elif activationCallBuffer[i] == 13009: loadPage(self, 10)
            elif activationCallBuffer[i] == 13010: loadPage(self, 11)
            elif activationCallBuffer[i] == 13011: loadPage(self, 12)
            elif activationCallBuffer[i] == 13012: loadPage(self, 13)
            elif activationCallBuffer[i] == 13013: loadPage(self, 1)
            else: return 0 #print("   UNIDENTIFIED ACTIVATION ID: " + str(activationCallBuffer[i]))
        #print("DATA LINKER: ACTIVATION CALL BUFFER END\n")

def messageInterpreter(self, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
    if ipcl_f_BinanceAPI[0] == True:
        while len(ipcl_f_BinanceAPI) > 1:
            msg = ipcl_f_BinanceAPI.pop(1)
            if msg == "TEST READ1":
                print("TEST READ1 SUCCESS!")
            elif msg == "TEST READ2":
                print("TEST READ2 SUCCESS!")
        ipcl_f_BinanceAPI[0] = False
            
    if ipcl_f_Data[0] == True:
        while len(ipcl_f_Data) > 1:
            msg = ipcl_f_Data.pop(1)
            if msg == "TEST READ1":
                print("TEST READ1 SUCCESS!")
            elif msg == "TEST READ2":
                print("TEST READ2 SUCCESS!")
        ipcl_f_Data[0] = False
            
    if ipcl_f_Tools[0] == True:
        while len(ipcl_f_Tools) > 1:
            msg = ipcl_f_Tools.pop(1)
            if msg == "TEST READ1":
                print("TEST READ1 SUCCESS!")
            elif msg == "TEST READ2":
                print("TEST READ2 SUCCESS!")
        ipcl_f_Tools[0] = False
            
    if ipcl_f_Trade[0] == True:
        while len(ipcl_f_Trade) > 1:
            msg = ipcl_f_Trade.pop(1)
            if msg == "TEST READ1":
                print("TEST READ1 SUCCESS!")
            elif msg == "TEST READ2":
                print("TEST READ2 SUCCESS!")
        ipcl_f_Trade[0] = False
            
    if ipcl_f_UserControl[0] == True:
        while len(ipcl_f_UserControl) > 1:
            msg = ipcl_f_UserControl.pop(1)
            if msg == "MOV-NAVPAGE-2":
                loadPage(self, 2)
            elif msg == "PASSWORD INCORRECT":
                self.pages[0].objects[0][4].textInfo[0] = "INCORRECT PASSWORD ENTERED"
                self.pages[0].objects[0][4].gFlag = True
        ipcl_f_UserControl[0] = False

def loadPage(self, pageNum):
    self.canvas.delete("all")
    for layerNum in range (len(self.pages[pageNum].objects)):
        for objectNum in range (len(self.pages[pageNum].objects[layerNum])):
            self.pages[pageNum].objects[layerNum][objectNum].gFlag = True
    self.pageNav = pageNum

    """
    print("")
    for i in range (len(self.pages[pageNum].objects)):
        print(self.pages[pageNum].objects[i])
    print("")
    """
# AUXILLARY FUNCTIONS END -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# INPUT EVENT FUNCTIONS ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def bindKeys(tkinter):
    tkinter.bind("<Key>", keyEvent)
    tkinter.bind("<KeyRelease>", keyReleaseEvent)
    tkinter.bind("<Button>", clickMouse)
    tkinter.bind("<ButtonRelease>", releaseMouse)
    tkinter.bind("<Motion>", mouseMoved)
    tkinter.bind("<MouseWheel>", mouseWheelMoved)

def keyEvent(event):
    keyEventFlagIndex = 0
    lastClickedKeyCodeIndex = 1
    lastClickedKeyIndex = 2
    shiftCheckIndex = 3

    keyStat[lastClickedKeyCodeIndex] = event.keycode

    if keyStat[lastClickedKeyCodeIndex] == 8: #BACKSAPCE
        keyStat[lastClickedKeyIndex] = "BACKSPACE"
    elif keyStat[lastClickedKeyCodeIndex] == 16: #SHIFT
        keyStat[shiftCheckIndex] = 1
        return 0
    elif keyStat[lastClickedKeyCodeIndex] == 37: #ARROW LEFT
        if keyStat[shiftCheckIndex] == 1: keyStat[lastClickedKeyIndex] = "SHIFTLEFT"
        else: keyStat[lastClickedKeyIndex] = "LEFT"
    elif keyStat[lastClickedKeyCodeIndex] == 38: #ARROW UP
        if keyStat[shiftCheckIndex] == 1: keyStat[lastClickedKeyIndex] = "SHIFTUP"
        else: keyStat[lastClickedKeyIndex] = "UP"
    elif keyStat[lastClickedKeyCodeIndex] == 39: #ARROW RIGHT
        if keyStat[shiftCheckIndex] == 1: keyStat[lastClickedKeyIndex] = "SHIFTRIGHT"
        else: keyStat[lastClickedKeyIndex] = "RIGHT"
    elif keyStat[lastClickedKeyCodeIndex] == 40: #ARROW DOWN
        if keyStat[shiftCheckIndex] == 1: keyStat[lastClickedKeyIndex] = "SHIFTDOWN"
        else: keyStat[lastClickedKeyIndex] = "DOWN"
    elif keyStat[lastClickedKeyCodeIndex] == 45: #INSERT
        keyStat[lastClickedKeyIndex] = "INSERT"
    elif keyStat[lastClickedKeyCodeIndex] >= 65 and keyStat[lastClickedKeyCodeIndex] <= 90:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(keyStat[lastClickedKeyCodeIndex] + 32)
        else: keyStat[lastClickedKeyIndex] = chr(keyStat[lastClickedKeyCodeIndex])
    elif keyStat[lastClickedKeyCodeIndex] >= 48 and keyStat[lastClickedKeyCodeIndex] <= 57:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(keyStat[lastClickedKeyCodeIndex])
        else:
            if keyStat[lastClickedKeyCodeIndex] == 48: keyStat[lastClickedKeyIndex] = chr(41)
            elif keyStat[lastClickedKeyCodeIndex] == 49: keyStat[lastClickedKeyIndex] = chr(33)
            elif keyStat[lastClickedKeyCodeIndex] == 50: keyStat[lastClickedKeyIndex] = chr(64)
            elif keyStat[lastClickedKeyCodeIndex] == 51: keyStat[lastClickedKeyIndex] = chr(35)
            elif keyStat[lastClickedKeyCodeIndex] == 52: keyStat[lastClickedKeyIndex] = chr(36)
            elif keyStat[lastClickedKeyCodeIndex] == 53: keyStat[lastClickedKeyIndex] = chr(37)
            elif keyStat[lastClickedKeyCodeIndex] == 54: keyStat[lastClickedKeyIndex] = chr(94)
            elif keyStat[lastClickedKeyCodeIndex] == 55: keyStat[lastClickedKeyIndex] = chr(38)
            elif keyStat[lastClickedKeyCodeIndex] == 56: keyStat[lastClickedKeyIndex] = chr(42)
            elif keyStat[lastClickedKeyCodeIndex] == 57: keyStat[lastClickedKeyIndex] = chr(40)
    elif keyStat[lastClickedKeyCodeIndex] == 186:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(59)
        else: keyStat[lastClickedKeyIndex] = chr(58)
    elif keyStat[lastClickedKeyCodeIndex] == 187:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(61)
        else: keyStat[lastClickedKeyIndex] = chr(43)
    elif keyStat[lastClickedKeyCodeIndex] == 188:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(44)
        else: keyStat[lastClickedKeyIndex] = chr(60)
    elif keyStat[lastClickedKeyCodeIndex] == 189:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(45)
        else: keyStat[lastClickedKeyIndex] = chr(95)
    elif keyStat[lastClickedKeyCodeIndex] == 190:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(46)
        else: keyStat[lastClickedKeyIndex] = chr(62)
    elif keyStat[lastClickedKeyCodeIndex] == 191:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(47)
        else: keyStat[lastClickedKeyIndex] = chr(63)
    elif keyStat[lastClickedKeyCodeIndex] == 192:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(96)
        else: keyStat[lastClickedKeyIndex] = chr(126)
    elif keyStat[lastClickedKeyCodeIndex] == 219:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(91)
        else: keyStat[lastClickedKeyIndex] = chr(123)
    elif keyStat[lastClickedKeyCodeIndex] == 220:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(92)
        else: keyStat[lastClickedKeyIndex] = chr(124)
    elif keyStat[lastClickedKeyCodeIndex] == 221:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(93)
        else: keyStat[lastClickedKeyIndex] = chr(125)
    elif keyStat[lastClickedKeyCodeIndex] == 222:
        if keyStat[shiftCheckIndex] == 0: keyStat[lastClickedKeyIndex] = chr(39)
        else: keyStat[lastClickedKeyIndex] = chr(34)
    else: return 0
    keyStat[keyEventFlagIndex] = 1

def keyReleaseEvent(event):
    keyStat[1] = event.keycode
    if keyStat[1] == 16:
        keyStat[3] = 0

def clickMouse(event):
    mouseStat[0] = 1
    mouseStat[3] = 1
    mouseStat[5] = mouseStat[1]
    mouseStat[6] = mouseStat[2]
    mouseStat[7] = event.num
def releaseMouse(event):
    mouseStat[0] = 1
    mouseStat[4] = 1
    mouseStat[8] = mouseStat[1]
    mouseStat[9] = mouseStat[2]
    mouseStat[10] = event.num
def mouseMoved(event):
    mouseStat[0] = 1
    mouseStat[1] = event.x
    mouseStat[2] = event.y
def mouseWheelMoved(event):
    mouseStat[11] = int(event.delta / 120)
    mouseStat[0] = 1
    print(mouseStat[11])

# INPUT EVENT FUNCTIONS END -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------