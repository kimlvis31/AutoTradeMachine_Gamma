import csv
from binance import Client
import os

class manager_BinanceAPI:
    def __init__(self):
        #Project Directory
        self.projDirectory = os.path.dirname(os.path.realpath(__file__))
        #BinanceAPI Manager Files
        self.path_binanceapiM = os.path.join(self.projDirectory + r"\data\m_BinanceAPI")
        #Path_CryptoCurrency K-Lines
        self.path_ccklF = os.path.join(self.projDirectory + r"\data\m_Data\ccRaw\klines")


        self.accountData = [False, "", ""]

        self.binanceAccount = Client()
        self.binanceDefault = Client()

        self.readingFromBinance = False

    def process(self, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
        if self.readingFromBinance == False:
            messageInterpreter(self, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl)

def messageInterpreter(self, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
    if ipcl_f_Data[0] == True:
        while len(ipcl_f_Data) > 1:
            msg = ipcl_f_Data.pop(1)
            if msg == "GETKLINES": #Expect [0]: "GETKLINES", [1]: "(SYMBOL)", [2]: "(TIME FROM)", [3]: "(TIME TO)", [4]: "(INTERVAL)"
                getKlines(self, ipcl_f_Data.pop(1), ipcl_f_Data.pop(1), ipcl_f_Data.pop(1), ipcl_f_Data.pop(1))
            elif msg == "TEST READ2":
                print("TEST READ2 SUCCESS!")
        ipcl_f_Data[0] = False
                
    if ipcl_f_GUI[0] == True:
        while len(ipcl_f_GUI) > 1:
            msg = ipcl_f_GUI.pop(1)
            if msg == "READP":
                btc = self.binanceDefault.get_all_tickers()
                print(btc)
                order = getKlines(self, 'BTCUSDT', "1 Dec, 2017", "2 Dec, 2017")
                #kline = getKlines(self, 'BTCUSDT', "1 Dec, 2017", "31 Dec, 2017")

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

def setupBinance(self, apiKey, secretKey):
    self.accountData = [True, apiKey, secretKey]

    self.binanceAccount = Client(apiKey, secretKey)

"""
Intervals: "1m", "3m", "5m", "15m", "30m", "1h", "2h", "4h", "6h", "8h", "12h", "1d", "3d", "1w", "1M"
"""
def getKlines(self, symbol, timeFrom, timeTo, interv = "1m"):
    print("\nMANAGER-BINANCE API: K-LINES DATA DOWNLOADING: " + str(symbol) + " " + str(interv) + " " + str(timeFrom) + " " + str(timeTo))
    self.readingFromBinance = True
    data = self.binanceDefault.futures_historical_klines(symbol = symbol, interval = interv, start_str = timeFrom, end_str = timeTo)
    self.readingFromBinance = False
    try:
        with open(os.path.join(self.path_ccklF, symbol + "_" + interv + ".csv"), 'w') as file :
            write = csv.writer(file)
            write.writerows(data)
        file.close()
        print("MANAGER-BINANCE API: K-LINES DATA DOWNLOADED: \n" + str(symbol) + " " + str(interv) + " " + str(timeFrom) + " " + str(timeTo))
    except: print("MANAGER-BINANCE API: ERROR OCCURED WHILE ATTEMPTING TO WRITE K-LINES DATA, CHECK IF THE FILE IS OPENED SOMEWHERE\n")

def getOrderBook(self, symbol, timeFrom, timeTo):
    orderBook = self.binanceDefault.get_orderbook_tickers(symbol, startTime = timeFrom, endTime = timeTo)
    return orderBook

"""
import csv

import ccxt
from binance.client import Client

class accessManager:
    userKey_API = ""
    userKey_Secret = ""
    client = Client()
    binance = ccxt.binance()

    def __init__(self):
        print("Access Manager Created!")
        with open("apikeys.txt") as f:
            lines = f.readlines()
            self.userKey_API = lines[0].strip()
            self.userKey_Secret  = lines[1].strip()
            self.client = Client(api_key = self.userKey_API, api_secret = self.userKey_Secret)
            self.binance = ccxt.binance(config={'apiKey' : self.userKey_API, 'secret' : self.userKey_Secret, 'enableRateLimit' : True})

    def getData(self):
        data = self.client.futures_historical_klines(symbol = "XRPUSDT", interval = '1h', start_str = "2020-01-06", end_str = "2023-06-20")
        with open('klinesRaw_XRPUSDT.csv', 'w') as file :
            write = csv.writer(file)
            write.writerows(data)
        
        print("Imported " + str(len(data)) + " days worth of data")
        
    def getBalance(self):
        balance = self.binance.fetch_balance(params={"type" : "spot"})
        print(balance['RSR'])


data = client.futures_historical_klines(
    symbol = "XRPUSDT",
    interval = '1d',
    start_str = "2020-01-06",
    end_str = "2023-06-20"
    )

with open('klinesRaw_XRPUSDT.csv', 'w') as file :
    write = csv.writer(file)
    write.writerows(data)
"""

