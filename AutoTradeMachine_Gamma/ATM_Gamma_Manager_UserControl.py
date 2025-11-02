import hashlib

class manager_UserControl:
    def __init__(self):
        self.passcode = "97da896849751ca9b7add2cb52e8c61ed2609b013327ad78da4e23a09011a621" #GammaBoi0723

        self.x = 0
        
    def process(self, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade):
        messageInterpreter(self, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade)
        

def messageInterpreter(self, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade):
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
                
    if ipcl_f_GUI[0] == True:
        while len(ipcl_f_GUI) > 1:
            msg = ipcl_f_GUI.pop(1)
            if msg == "A":
                print("A READ!")
            elif msg == "ENTERED-PASSWORD":
                tempRead = ipcl_f_GUI.pop(1)
                hashedCode = hashlib.sha256(tempRead.encode()).hexdigest()
                if self.passcode == hashedCode:
                    ipcl_t_GUI.append("MOV-NAVPAGE-2")
                    print("MANAGER-USER CONTROL: AUTHENTICATION SUCCESS")
                else: 
                    ipcl_t_GUI.append("PASSWORD INCORRECT")
                    print("MANAGER-USER CONTROL: AUTHENTICATION FAILED")
                ipcl_t_GUI[0] = True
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
