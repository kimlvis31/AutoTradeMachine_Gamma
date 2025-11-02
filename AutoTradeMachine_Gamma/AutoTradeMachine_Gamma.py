#ATM Modules
from os import system
from ATM_Gamma_Manager_BinanceAPI import manager_BinanceAPI
from ATM_Gamma_Manager_Data import manager_Data
from ATM_Gamma_Manager_GUI import manager_GUI
from ATM_Gamma_Manager_Tools import manager_Tools
from ATM_Gamma_Manager_Trade import manager_Trade
from ATM_Gamma_Manager_UserControl import manager_UserControl

#Python Modules
import multiprocessing
import time

# Processing Functions ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#Process : m_BinanceAPI
def process0(systemMsg, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
    print("PROCESS0: PROCESS STARTED")
    m_BinanceAPI = manager_BinanceAPI()
    processTimer = [0, 0, 0] #[0]: Last Loop Start Time, [1]: Current Loop Start Time, [2]: Processing Time
    while systemMsg[1] == False:
        if (time.perf_counter_ns() - processTimer[0]) >= (systemMsg[7] * 1000000):
            processTimer[1] = time.perf_counter_ns()
            #print("PROCESS0: Processing Time:{:.3f}".format(processTimer[2] / 1000000) + " ms     Loop Time:{:.3f}".format((processTimer[1] - processTimer[0]) / 1000000) + " ms     System Defined Loop Time:" + str(systemMsg[7]) + " ms")
            systemMsg[13] = (processTimer[1] - processTimer[0]) / 1000000
            systemMsg[19] = processTimer[2] / 1000000
            processTimer[2] = time.perf_counter_ns()
            m_BinanceAPI.process(ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl)
            processTimer[2] = time.perf_counter_ns() - processTimer[2]
            processTimer[0] = processTimer[1]
    print("PROCESS0: PROCESS TERMINATED")

#Process : m_Data
def process1(systemMsg, ipcl_f_BinanceAPI, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
    print("PROCESS1: PROCESS STARTED")
    m_Data = manager_Data()
    processTimer = [0, 0, 0] #[0]: Last Loop Start Time, [1]: Current Loop Start Time, [2]: Processing Time
    while systemMsg[2] == False:
        if (time.perf_counter_ns() - processTimer[0]) >= (systemMsg[8] * 1000000):
            processTimer[1] = time.perf_counter_ns()
            #print("PROCESS1: Processing Time:{:.3f}".format(processTimer[2] / 1000000) + " ms     Loop Time:{:.3f}".format((processTimer[1] - processTimer[0]) / 1000000) + " ms     System Defined Loop Time:" + str(systemMsg[8]) + " ms")
            systemMsg[14] = (processTimer[1] - processTimer[0]) / 1000000
            systemMsg[20] = processTimer[2] / 1000000
            processTimer[2] = time.perf_counter_ns()
            m_Data.process(ipcl_f_BinanceAPI, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl)
            processTimer[2] = time.perf_counter_ns() - processTimer[2]
            processTimer[0] = processTimer[1]
    print("PROCESS1: PROCESS TERMINATED")
#Process : m_GUI
def process2(systemMsg, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
    print("PROCESS2: PROCESS STARTED")
    m_GUI = manager_GUI()
    processTimer = [0, 0, 0] #[0]: Last Loop Start Time, [1]: Current Loop Start Time, [2]: Processing Time
    def m_GUI_mainer0(systemMsg, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl):
        if systemMsg[3] == True: m_GUI.window.destroy()
        else:
            if (time.perf_counter_ns() - processTimer[0]) >= (systemMsg[9] * 1000000):
                processTimer[1] = time.perf_counter_ns() #Current Loop Time Record
                #print("PROCESS2: Processing Time:{:.3f}".format(processTimer[2] / 1000000) + " ms     Loop Time:{:.3f}".format((processTimer[1] - processTimer[0]) / 1000000) + " ms     System Defined Loop Time:" + str(systemMsg[9]) + " ms")
                systemMsg[15] = (processTimer[1] - processTimer[0]) / 1000000
                systemMsg[21] = processTimer[2] / 1000000
                processTimer[2] = time.perf_counter_ns() #Processing Start Time Record
                m_GUI.process(ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl)
                processTimer[2] = time.perf_counter_ns()- processTimer[2]
                processTimer[0] = processTimer[1] #Last Loop Time Record
        m_GUI.window.after_idle(m_GUI_mainer0, systemMsg, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl)
    m_GUI.window.after(100, m_GUI_mainer0, systemMsg, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_Tools, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_Tools, ipcl_t_Trade, ipcl_t_UserControl)
    m_GUI.window.mainloop()
    print("PROCESS2: PROCESS TERMINATED")
#Process : m_Tools
def process3(systemMsg, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Trade, ipcl_t_UserControl):
    print("PROCESS3: PROCESS STARTED")
    m_Tools = manager_Tools()
    processTimer = [0, 0, 0] #[0]: Last Loop Start Time, [1]: Current Loop Start Time, [2]: Processing Time
    while systemMsg[4] == False:
        if (time.perf_counter_ns() - processTimer[0]) >= (systemMsg[10] * 1000000):
            processTimer[1] = time.perf_counter_ns()
            #print("PROCESS3: Processing Time:{:.3f}".format(processTimer[2] / 1000000) + " ms     Loop Time:{:.3f}".format((processTimer[1] - processTimer[0]) / 1000000) + " ms     System Defined Loop Time:" + str(systemMsg[10]) + " ms")
            systemMsg[16] = (processTimer[1] - processTimer[0]) / 1000000
            systemMsg[22] = processTimer[2] / 1000000
            processTimer[2] = time.perf_counter_ns()
            m_Tools.process(ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Trade, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Trade, ipcl_t_UserControl)
            processTimer[2] = time.perf_counter_ns() - processTimer[2]
            processTimer[0] = processTimer[1]
    print("PROCESS3: PROCESS TERMINATED")
#Process : m_Trade
def process4(systemMsg, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_UserControl):
    print("PROCESS4: PROCESS STARTED")
    m_Trade = manager_Trade()
    processTimer = [0, 0, 0] #[0]: Last Loop Start Time, [1]: Current Loop Start Time, [2]: Processing Time
    while systemMsg[5] == False:
        if (time.perf_counter_ns() - processTimer[0]) >= (systemMsg[11] * 1000000):
            processTimer[1] = time.perf_counter_ns()
            #print("PROCESS4: Processing Time:{:.3f}".format(processTimer[2] / 1000000) + " ms     Loop Time:{:.3f}".format((processTimer[1] - processTimer[0]) / 1000000) + " ms     System Defined Loop Time:" + str(systemMsg[11]) + " ms")
            systemMsg[17] = (processTimer[1] - processTimer[0]) / 1000000
            systemMsg[23] = processTimer[2] / 1000000
            processTimer[2] = time.perf_counter_ns()
            m_Trade.process(ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_UserControl, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_UserControl)
            processTimer[2] = time.perf_counter_ns() - processTimer[2]
            processTimer[0] = processTimer[1]
    print("PROCESS4: PROCESS TERMINATED")
#Process : m_UserControl
def process5(systemMsg, ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade):
    print("PROCESS5: PROCESS STARTED")
    m_UserControl = manager_UserControl()
    processTimer = [0, 0, 0] #[0]: Last Loop Start Time, [1]: Current Loop Start Time, [2]: Processing Time
    while systemMsg[6] == False:
        if (time.perf_counter_ns() - processTimer[0]) >= (systemMsg[12] * 1000000):
            processTimer[1] = time.perf_counter_ns()
            #print("PROCESS5: Processing Time:{:.3f}".format(processTimer[2] / 1000000) + " ms     Loop Time:{:.3f}".format((processTimer[1] - processTimer[0]) / 1000000) + " ms     System Defined Loop Time:" + str(systemMsg[12]) + " ms")
            systemMsg[18] = (processTimer[1] - processTimer[0]) / 1000000
            systemMsg[24] = processTimer[2] / 1000000
            processTimer[2] = time.perf_counter_ns()
            m_UserControl.process(ipcl_f_BinanceAPI, ipcl_f_Data, ipcl_f_GUI, ipcl_f_Tools, ipcl_f_Trade, ipcl_t_BinanceAPI, ipcl_t_Data, ipcl_t_GUI, ipcl_t_Tools, ipcl_t_Trade)
            processTimer[2] = time.perf_counter_ns() - processTimer[2]
            processTimer[0] = processTimer[1]
    print("PROCESS5: PROCESS TERMINATED")
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    multiprocessing.freeze_support()

    #Inter-Processes Communication List
    """
    From m_BinanceAPI
        interProcComLists[0]  : to m_Data
        interProcComLists[1]  : to m_GUI
        interProcComLists[2]  : to m_Tools
        interProcComLists[3]  : to m_Trade
        interProcComLists[4]  : to m_UserControl
    From m_Data
        interProcComLists[5]  : to m_BinanceAPI
        interProcComLists[6]  : to m_GUI
        interProcComLists[7]  : to m_Tools
        interProcComLists[8]  : to m_Trade
        interProcComLists[9]  : to m_UserControl
    From m_GUI
        interProcComLists[10] : to m_BinanceAPI
        interProcComLists[11] : to m_Data
        interProcComLists[12] : to m_Tools
        interProcComLists[13] : to m_Trade
        interProcComLists[14] : to m_UserControl
    From m_Tools
        interProcComLists[15] : to m_BinanceAPI
        interProcComLists[16] : to m_Data
        interProcComLists[17] : to m_GUI
        interProcComLists[18] : to m_Trade
        interProcComLists[19] : to m_UserControl
    From m_Trade
        interProcComLists[20] : to m_BinanceAPI
        interProcComLists[21] : to m_Data
        interProcComLists[22] : to m_GUI
        interProcComLists[23] : to m_Tools
        interProcComLists[24] : to m_UserControl
    From m_UserControl
        interProcComLists[25] : to m_BinanceAPI
        interProcComLists[26] : to m_Data
        interProcComLists[27] : to m_GUI
        interProcComLists[28] : to m_Tools
        interProcComLists[29] : to m_Trade
    """
    interProcComLists = []
    mp_manager = multiprocessing.Manager()
    for i in range (30):
        interProcComLists.append(mp_manager.list())
    for i in range (len(interProcComLists)):
        interProcComLists[i].append(False)

    #SystemMessage
    systemMsg = mp_manager.list()

    systemMsg.append(False) #[0]  [W] System Termination Flag
    systemMsg.append(False) #[1]  [W] Process0 Termination Flag
    systemMsg.append(False) #[2]  [W] Process1 Termination Flag
    systemMsg.append(False) #[3]  [W] Process2 Termination Flag
    systemMsg.append(False) #[4]  [W] Process3 Termination Flag
    systemMsg.append(False) #[5]  [W] Process4 Termination Flag
    systemMsg.append(False) #[6]  [W] Process5 Termination Flag
    systemMsg.append(1000)    #[7]  [W] Process0 System Defined Loop Time
    systemMsg.append(1000)  #[8]  [W] Process1 System Defined Loop Time
    systemMsg.append(10)    #[9]  [W] Process2 System Defined Loop Time
    systemMsg.append(1000)  #[10] [W] Process3 System Defined Loop Time
    systemMsg.append(1000)  #[11] [W] Process4 System Defined Loop Time
    systemMsg.append(10)    #[12] [W] Process5 System Defined Loop Time
    systemMsg.append(0)     #[13] [R] Process0 Last Loop Time
    systemMsg.append(0)     #[14] [R] Process1 Last Loop Time
    systemMsg.append(0)     #[15] [R] Process2 Last Loop Time
    systemMsg.append(0)     #[16] [R] Process3 Last Loop Time
    systemMsg.append(0)     #[17] [R] Process4 Last Loop Time
    systemMsg.append(0)     #[18] [R] Process5 Last Loop Time
    systemMsg.append(0)     #[19] [R] Process0 Last Processing Time
    systemMsg.append(0)     #[20] [R] Process1 Last Processing Time
    systemMsg.append(0)     #[21] [R] Process2 Last Processing Time
    systemMsg.append(0)     #[22] [R] Process3 Last Processing Time
    systemMsg.append(0)     #[23] [R] Process4 Last Processing Time
    systemMsg.append(0)     #[24] [R] Process5 Last Processing Time

    #Processes Spawning
    processes = []
    processes.append(multiprocessing.Process(name = "ATM_Gamma_Process0", target = process0, args = (systemMsg, interProcComLists[5], interProcComLists[10], interProcComLists[15], interProcComLists[20], interProcComLists[25], interProcComLists[0], interProcComLists[1], interProcComLists[2], interProcComLists[3], interProcComLists[4])))
    processes.append(multiprocessing.Process(name = "ATM_Gamma_Process1", target = process1, args = (systemMsg, interProcComLists[0], interProcComLists[11], interProcComLists[16], interProcComLists[21], interProcComLists[26], interProcComLists[5], interProcComLists[6], interProcComLists[7], interProcComLists[8], interProcComLists[9])))
    processes.append(multiprocessing.Process(name = "ATM_Gamma_Process2", target = process2, args = (systemMsg, interProcComLists[1], interProcComLists[6], interProcComLists[17], interProcComLists[22], interProcComLists[27], interProcComLists[10], interProcComLists[11], interProcComLists[12], interProcComLists[13], interProcComLists[14])))
    processes.append(multiprocessing.Process(name = "ATM_Gamma_Process3", target = process3, args = (systemMsg, interProcComLists[2], interProcComLists[7], interProcComLists[12], interProcComLists[23], interProcComLists[28], interProcComLists[15], interProcComLists[16], interProcComLists[17], interProcComLists[18], interProcComLists[19])))
    processes.append(multiprocessing.Process(name = "ATM_Gamma_Process4", target = process4, args = (systemMsg, interProcComLists[3], interProcComLists[8], interProcComLists[13], interProcComLists[18], interProcComLists[28], interProcComLists[20], interProcComLists[21], interProcComLists[22], interProcComLists[23], interProcComLists[24])))
    processes.append(multiprocessing.Process(name = "ATM_Gamma_Process5", target = process5, args = (systemMsg, interProcComLists[4], interProcComLists[9], interProcComLists[14], interProcComLists[19], interProcComLists[24], interProcComLists[25], interProcComLists[26], interProcComLists[27], interProcComLists[28], interProcComLists[29])))

    #Processes Start
    print("***** SYSTEM: STARTING PROCESSES *****")
    for i in range (len(processes)):
        processes[i].start()

    while systemMsg[0] == False:
        userInput = input()
        if userInput == "TERMINATE SYSTEM": 
            systemMsg[0:6] = (True, True, True, True, True, True, True)
        elif userInput == "TERMINATE PROCESS0": 
            systemMsg[1] = True
        elif userInput == "TERMINATE PROCESS1": 
            systemMsg[2] = True
        elif userInput == "TERMINATE PROCESS2": 
            systemMsg[3] = True
        elif userInput == "TERMINATE PROCESS3": 
            systemMsg[4] = True
        elif userInput == "TERMINATE PROCESS4": 
            systemMsg[5] = True
        elif userInput == "TERMINATE PROCESS5": 
            systemMsg[6] = True
        elif userInput == "READ IPCB0":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 0 *****")
            print(interProcComLists[0])
        elif userInput == "READ IPCB1":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 1 *****")
            print(interProcComLists[1])
        elif userInput == "READ IPCB2":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 2 *****")
            print(interProcComLists[2])
        elif userInput == "READ IPCB3":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 3 *****")
            print(interProcComLists[3])
        elif userInput == "READ IPCB4":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 4 *****")
            print(interProcComLists[4])
        elif userInput == "READ IPCB5":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 5 *****")
            print(interProcComLists[5])
        elif userInput == "READ IPCB6":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 6 *****")
            print(interProcComLists[6])
        elif userInput == "READ IPCB7":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 7 *****")
            print(interProcComLists[7])
        elif userInput == "READ IPCB8":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 8 *****")
            print(interProcComLists[8])
        elif userInput == "READ IPCB9":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 9 *****")
            print(interProcComLists[9])
        elif userInput == "READ IPCB10":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 10 *****")
            print(interProcComLists[10])
        elif userInput == "READ IPCB11":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 11 *****")
            print(interProcComLists[11])
        elif userInput == "READ IPCB12":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 12 *****")
            print(interProcComLists[12])
        elif userInput == "READ IPCB13":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 13 *****")
            print(interProcComLists[13])
        elif userInput == "READ IPCB14":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 14 *****")
            print(interProcComLists[14])
        elif userInput == "READ IPCB15":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 15 *****")
            print(interProcComLists[15])
        elif userInput == "READ IPCB16":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 16 *****")
            print(interProcComLists[16])
        elif userInput == "READ IPCB17":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 17 *****")
            print(interProcComLists[17])
        elif userInput == "READ IPCB18":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 18 *****")
            print(interProcComLists[18])
        elif userInput == "READ IPCB19":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 19 *****")
            print(interProcComLists[19])
        elif userInput == "READ IPCB20":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 20 *****")
            print(interProcComLists[20])
        elif userInput == "READ IPCB21":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 21 *****")
            print(interProcComLists[21])
        elif userInput == "READ IPCB22":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 22 *****")
            print(interProcComLists[22])
        elif userInput == "READ IPCB23":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 23 *****")
            print(interProcComLists[23])
        elif userInput == "READ IPCB24":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 24 *****")
            print(interProcComLists[24])
        elif userInput == "READ IPCB25":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 25 *****")
            print(interProcComLists[25])
        elif userInput == "READ IPCB26":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 26 *****")
            print(interProcComLists[26])
        elif userInput == "READ IPCB27":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 27 *****")
            print(interProcComLists[27])
        elif userInput == "READ IPCB28":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 28 *****")
            print(interProcComLists[28])
        elif userInput == "READ IPCB29":
            print("***** SYSTEM: READING INTER-PROCESSES COMMUNICATION BUFFER 29 *****")
            print(interProcComLists[29])
        elif userInput == "READ SYSTEMMSG":
            print("***** SYSTEM: READING SYSTEM CONTROL MESSAGE *****")
            print("\nTermination Flags : [System, Process0, Process1, Process2, Process3, Process4, Process5]")
            print(systemMsg[0:7])
            print("\nSystem Defined Loop Time [ms] : [Process0, Process1, Process2, Process3, Process4, Process5]")
            print(systemMsg[7:13])
            print("\nLast Loop Time [ms] : [Process0, Process1, Process2, Process3, Process4, Process5]")
            print(systemMsg[13:19])
            print("\nLast Processing Time [ms] : [Process0, Process1, Process2, Process3, Process4, Process5]")
            print(str(systemMsg[19:25]) + "\n")
        elif userInput[0:4] == "SET ":
            if userInput[4:7] == "PLT" and userInput[7:8].isnumeric() and int(userInput[7:8]) >= 0 and int(userInput[7:8]) <= 5 and userInput[9:len(userInput)].isnumeric():
                print("*** SYSTEM: EDITED! [PLT" + str(userInput[7:8]) + "] - [" + str(systemMsg[7 + int(userInput[7:8])]) + " -> " + str(userInput[9:len(userInput)]) + "]")
                systemMsg[7 + int(userInput[7:8])] = int(userInput[9:len(userInput)])
                print("")
            else: print("***** SYSTEM: UNDEFINED COMMAND *****")
        else: print("***** SYSTEM: UNDEFINED COMMAND *****")

    #Wait For Processes Termination
    for i in range (len(processes)):
        processes[i].join()

    print("***** SYSTEM: ALL PROCESSES TERMINATED *****")

