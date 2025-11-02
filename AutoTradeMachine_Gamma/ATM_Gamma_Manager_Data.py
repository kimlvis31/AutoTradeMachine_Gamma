import os
from PIL import Image, ImageDraw
import csv
import numpy
import matplotlib.pyplot as plt
import time

class manager_Data:
    def __init__(self):
        #To [0]: BinanceAPI, [1]: GUI, [2]: Tools, [3]: Trade, [4]: UserControl
        self.ipcl_t_list = [[],[],[],[],[]]

        self.projDirectory = os.path.dirname(os.path.realpath(__file__))

        #DATA Manager Files
        self.path_dataM = os.path.join(self.projDirectory + r"\data\m_Data")
        if os.path.isfile(os.path.join(self.path_dataM, 'ccTrackList.txt')):
            ccTrackListFile = readTxt(os.path.join(self.path_dataM, 'ccTrackList.txt'))
            self.ccTrackList = [[],[],[],[],[],[]]
            for i in range (len(ccTrackListFile)):
                words = ccTrackListFile[i].split(" ")
                print(words)
                self.ccTrackList[0].append(words[0])
                self.ccTrackList[1].append(words[1])
                self.ccTrackList[2].append(words[2])
                self.ccTrackList[3].append(0)
                self.ccTrackList[4].append(0)
                self.ccTrackList[5].append(words[3] == "TRUE")
            print("MANAGER-DATA: CRYPTOCURRENCY TRACK LIST IMPORT COMPLETE!")
        else: print("MANAGER-DATA: THERE EXISTS NO CRYPTOCURRENCY TRACK LIST - File Not Found: 'ccTrackList.txt'")
        #print(self.ccTrackList)

        #Path_CryptoCurrency K-Lines
        self.path_ccklF = os.path.join(self.projDirectory + r"\data\m_Data\ccRaw\klines")




        update_CCRFList(self)

        #print(str(self.ccTrackList[0]) + str(self.ccTrackList[1]) + str(self.ccTrackList[2]) + str(self.ccTrackList[3]) + str(self.ccTrackList[4]) + str(self.ccTrackList[5]))

    def process(self, ipcl_f_BinanceAPI, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
        messageInterpreter(self, ipcl_f_BinanceAPI, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl)

        #update_KLinesRaw(self)

def update_CCRFList(self):
    for filename in os.listdir(self.path_ccklF):
        target = filename[0:-4]
        print(target)
    """
        if filename in self.ccTrackList[0]:
            index = self.ccTrackList[0].index(filename)
            data = readCSV(os.path.join(self.path_ccklF, filename))
            if len(data) > 0: 
                self.ccTrackList[1][index] = data[0][0]; self.ccTrackList[2][index] = data[-1][0]
                print("MANAGER-DATA: CRYPTOCURRENCY K-LINE DATA FOUND: '" + str(filename) + "'")
            else: 
                print("MANAGER-DATA: CRYPTOCURRENCY K-LINE DATA NOT ACCEPTABLE: '" + str(filename) + "' PLEASE MANUALLY CHECK THE FILE")
        else: print("MANAGER-DATA: CRYPTOCURRENCY K-LINE DATA NOT IN THE TRACK LIST FOUND: '" + str(filename))
    
    for i in range (len(self.ccTrackList[0])):
        if self.ccTrackList[1][i] == 0 and self.ccTrackList[2][i] == 0: 
            print("MANAGER-DATA: CRYPTOCURRENCY K-LINE DATA NOT FOUND: '" + str(self.ccTrackList[0][i]) + "' (DATA DOWNLOAD WILL BE ATTEMPTED)")
            symbol = self.ccTrackList[0][i][0:-7]; interval = self.ccTrackList[0][i][-6:-4]
            writeToBinanceAPI(self, ["GETKLINES", symbol, "1900-01-01", "Now", interval])

    #print(self.list_ccrf)
    """

def update_KLinesRaw(self):
    writeToBinanceAPI(self, ["GETKLINES", "ETHUSDT", "2020-01-01", "2020-03-10", "1m"])

    return 0








def create_chartImage(self):
    f = open('XRPUSDT.csv', 'r')
    rdr = csv.reader(f)
    templist = []
    #cropped.save(r"D:\Development\Studies\ATM\AutoTradeMachine_Gamma\AutoTradeMachine_Gamma\newImage.png")

    

    for line in rdr:
        if len(line) > 0: templist.append(line)

    f.close()
     
    """
    [0]: Open Time
    [1]: Open Price
    [2]: High Price
    [3]: Low Price
    [4]: Close Price
    [5]: Volume
    [6]: Close Time
    [7]: Quote Asset Volume
    [8]: Number of Trades
    [9]: Taker Buy Base Asset Volume
    [10]: Taker Buy Quote Asset Volume
    """
    #[0]: Open Time
    print(len(templist))

    maxValue = templist[0][2]
    minValue = templist[0][3]

    openPrices = []

    for i in range(len(templist)):
        if maxValue < templist[i][2]: maxValue = templist[i][2]
        if minValue > templist[i][3]: minValue = templist[i][3]
        openPrices.append(float(templist[i][1]))
        
    print("MAX: " + str(maxValue))
    print("MIN: " + str(minValue))

    pixelPerHeightValue = int((3000 - 20) / (float(maxValue) * 1.1))
    barwidth = 5

    print(pixelPerHeightValue)

    img = Image.new(mode = "RGBA", size = (20 + barwidth * len(templist), 3000), color = (255, 255, 255, 255))

    draw = ImageDraw.Draw(img)

    color_minus = "salmon"
    color_plus = "lightblue"
    
    for i in range(len(templist)):
        openPrice = float(templist[i][1])
        highPrice = float(templist[i][2])
        lowPrice = float(templist[i][3])
        closePrice = float(templist[i][4])

        if closePrice < openPrice:
            draw.rectangle((10 + i * barwidth, 
                            2990 - openPrice * pixelPerHeightValue,
                            10 + (i+1) * barwidth - 1, 
                            2990 - closePrice * pixelPerHeightValue),
                           fill = color_minus)
            draw.line((10 + i * barwidth + 2, 2990 - highPrice * pixelPerHeightValue, 10 + i * barwidth + 2, 2990 - lowPrice * pixelPerHeightValue), fill = color_minus, width = 1)
        else:
            draw.rectangle((10 + i * barwidth, 
                            2990 - closePrice * pixelPerHeightValue,
                            10 + (i+1) * barwidth - 1, 
                            2990 - openPrice * pixelPerHeightValue),
                           fill = color_plus)
            draw.line((10 + i * barwidth + 2, 2990 - highPrice * pixelPerHeightValue, 10 + i * barwidth + 2, 2990 - lowPrice * pixelPerHeightValue), fill = color_plus, width = 1)
            
    print("SAVING...")
    img.resize((1920,1080))
    img.save(r"D:\Development\Studies\ATM\AutoTradeMachine_Gamma\AutoTradeMachine_Gamma\tester.png")
    
    

def messageInterpreter(self, ipcl_f_BinanceAPI, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
    if ipcl_f_BinanceAPI[0] == True:
        while len(ipcl_f_BinanceAPI) > 1:
            msg = ipcl_f_BinanceAPI.pop(1)
            if msg == "TEST READ1":
                print("TEST READ1 SUCCESS!")
            elif msg == "TEST READ2":
                print("TEST READ2 SUCCESS!")
        ipcl_f_BinanceAPI[0] = False
                
    if ipcl_f_GUI[0] == True:
        while len(ipcl_f_GUI) > 1:
            msg = ipcl_f_GUI.pop(1)
            if msg == "TEST READ1":
                print("TEST READ1 SUCCESS!")
            elif msg == "TEST READ2":
                print("TEST READ2 SUCCESS!")
        ipcl_f_GUI[0] = False
                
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
            if msg == "TEST READ1":
                print("TEST READ1 SUCCESS!")
            elif msg == "TEST READ2":
                print("TEST READ2 SUCCESS!")
        ipcl_f_UserControl[0] = False
        
    if len(self.ipcl_t_list[0]) > 0:
        while len(self.ipcl_t_list[0]) > 0: ipcl_t_BinanceAPI.append(self.ipcl_t_list[0].pop(0))
        ipcl_t_BinanceAPI[0] = True


        

def readCSV(address):
    returnList = []
    with open(address, newline = '') as csvFile:
        reader = csv.reader(csvFile)
        for row in reader:
            if row: returnList.append(row)
    return returnList

def readTxt(address):
    returnList = []
    with open(address, 'r') as txtFile:
        lines = txtFile.readlines()
        for line in lines:
            if line: returnList.append(line.strip())
    return returnList

def writeToBinanceAPI(self, msg):
    if type(msg) is list:
        for i in range (len(msg)): self.ipcl_t_list[0].append(msg[i])
    elif type(msg) is str: 
        self.ipcl_t_list[0].append(msg)
def writeToGUI(self, msg):
    if type(msg) is list:
        for i in range (len(msg)): self.ipcl_t_list[1].append(msg[i])
    elif type(msg) is str: 
        self.ipcl_t_list[1].append(msg)
def writeToTools(self, msg):
    if type(msg) is list:
        for i in range (len(msg)): self.ipcl_t_list[2].append(msg[i])
    elif type(msg) is str: 
        self.ipcl_t_list[2].append(msg)
def writeToTrade(self, msg):
    if type(msg) is list:
        for i in range (len(msg)): self.ipcl_t_list[3].append(msg[i])
    elif type(msg) is str: 
        self.ipcl_t_list[3].append(msg)
def writeToUserControl(self, msg):
    if type(msg) is list:
        for i in range (len(msg)): self.ipcl_t_list[4].append(msg[i])
    elif type(msg) is str: 
        self.ipcl_t_list[4].append(msg)

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------