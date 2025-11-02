import time
import os
from PIL import Image, ImageTk, ImageDraw

COLOR_HIGHLIGHT = "lightskyblue"

# PAGE OBJECT -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
class guiO_Page:
    def __init__(self):
        self.objects = [[]]
        self.statusCheckIndex = [[]]
        self.activationCallBuffer = []

    def updatePage(self, mouseStat, keyStat):
        self.activationCallBuffer.clear()
        activationCall = 0
        for layerNum in range (len(self.statusCheckIndex)):
            for i in range (len(self.statusCheckIndex[layerNum])):
                activationCall = self.objects[layerNum][self.statusCheckIndex[layerNum][i]].update(mouseStat, keyStat)
                if activationCall != 0: self.activationCallBuffer.append(activationCall)
        return self.activationCallBuffer

    def drawPage(self, canvas):
        for layerNum in range (len(self.objects)):
            for objectNum in range (len(self.objects[layerNum])):
                self.objects[layerNum][objectNum].draw(canvas)

    def addObject(self, layerNum, guiObject):
        #If requested layer address is higher than the existing layer numbers, add as many layers as needed
        while layerNum > (len(self.objects) - 1):
            self.objects.append([])
            self.statusCheckIndex.append([])
        #Add the object to the specified layer address
        self.objects[layerNum].append(guiObject)
        if guiObject.objectClass == 1: self.statusCheckIndex[layerNum].append(len(self.objects[layerNum]) - 1)
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# BASE OBJECTS ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#   ACTIVE OBJECTS --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
class guiO_button_typeA:
    def __init__(self, xPos, yPos, width, height, text = "B_TypeA", textSize = 12, textColor = "black", activationCallID = 0):
        self.vertices = [xPos, yPos, xPos + width - 1, yPos + height - 1]
        self.textInfo = [text, textSize, textColor]
        self.activationCallID = activationCallID
        self.status = 0
        self.cLabels = []
        self.gFlag = False
        self.objectClass = 1
    def update(self, mouseStat, keyStat):
        if self.status == 0: #When in "Default Mode", check for hovering
            if ((self.vertices[0] <= mouseStat[1]) and (self.vertices[2] >= mouseStat[1])) and ((self.vertices[1] <= mouseStat[2]) and (self.vertices[3] >= mouseStat[2])):
                self.status = 1
                self.gFlag = True
        elif self.status == 1: #When in "Hovered Mode", check for clicking
            if ((self.vertices[0] > mouseStat[1]) or (self.vertices[2] < mouseStat[1])) or ((self.vertices[1] > mouseStat[2]) or (self.vertices[3] < mouseStat[2])):
                self.status = 0
                self.gFlag = True
            elif mouseStat[3] == True:
                self.status = 2
                self.gFlag = True
        elif self.status == 2: #When in "Clicked Mode", check for moving out or button releasing
            if ((self.vertices[0] > mouseStat[1]) or (self.vertices[2] < mouseStat[1])) or ((self.vertices[1] > mouseStat[2]) or (self.vertices[3] < mouseStat[2])):
                self.status = 0
                self.gFlag = True
            elif mouseStat[4] == True: #Button Activated
                self.status = 0
                self.gFlag = True
                return self.activationCallID
        return 0
    def draw(self, canvas):
        if self.gFlag == True:
            for i in range (len(self.cLabels)): canvas.delete(self.cLabels[i])
            self.cLabels.clear()
            if self.status == 0: #Default Mode
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = "white", outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "snow", outline = "snow"))
            elif self.status == 1: #Hovered Mode
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "snow", outline = "snow"))
            elif self.status == 2: #Clicked On Mode
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "whitesmoke", outline = "whitesmoke"))
            elif self.status == 3: #Pressed Down Mode
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "whitesmoke", outline = "whitesmoke"))
            elif self.status == 4: #Deactivated Mode
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = "white", outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "lightgrey", outline = "lightgrey"))
            self.cLabels.append(canvas.create_text(self.vertices[0] + (self.vertices[2] - self.vertices[0]) / 2, self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2, text = self.textInfo[0], font = ("Times New Roman", self.textInfo[1], "bold"), fill = self.textInfo[2], anchor = "center"))
            self.gFlag = False
class guiO_switch_binary_typeA:
    def __init__(self, xPos, yPos, width, height, colors = ("lightgreen", "grey"), switchStatus = False, activationCallID = 0):
        self.vertices = [xPos, yPos, xPos + width - 1, yPos + height - 1]
        self.colors = [colors[0], colors[1]]
        self.switchStatus = switchStatus
        self.activationCallID = activationCallID
        self.status = 0
        self.cLabels = []
        self.gFlag = False
        self.objectClass = 1
    def update(self, mouseStat, keyStat):
        if self.status == 0: #When in "Default Mode", check for hovering
            if ((self.vertices[0] <= mouseStat[1]) and (self.vertices[2] >= mouseStat[1])) and ((self.vertices[1] <= mouseStat[2]) and (self.vertices[3] >= mouseStat[2])):
                self.status = 1
                self.gFlag = True
        elif self.status == 1: #When in "Hovered Mode", check for clicking
            if ((self.vertices[0] > mouseStat[1]) or (self.vertices[2] < mouseStat[1])) or ((self.vertices[1] > mouseStat[2]) or (self.vertices[3] < mouseStat[2])):
                self.status = 0
                self.gFlag = True
            elif mouseStat[3] == True:
                self.status = 2
                self.gFlag = True
        elif self.status == 2: #When in "Clicked Mode", check for moving out or button releasing
            if ((self.vertices[0] > mouseStat[1]) or (self.vertices[2] < mouseStat[1])) or ((self.vertices[1] > mouseStat[2]) or (self.vertices[3] < mouseStat[2])):
                self.status = 0
                self.gFlag = True
            elif mouseStat[4] == True: #Button Activated
                self.status = 0
                self.switchStatus = not self.switchStatus
                self.gFlag = True
                return self.activationCallID
        return 0
    def draw(self, canvas):
        if self.gFlag == True: 
            for i in range (len(self.cLabels)):
                canvas.delete(self.cLabels[i])
            self.cLabels.clear()
            if self.status == 0:
                if self.switchStatus == False:
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = "white", outline = "silver"))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = self.colors[1], outline = self.colors[1]))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 5, self.vertices[1] + 5, self.vertices[0] + 5 + ((self.vertices[2] - self.vertices[0]) * 0.3), self.vertices[3] - 5, fill = "white", outline = ""))
                else:
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = "white", outline = "silver"))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = self.colors[0], outline = self.colors[0]))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[2] - 5, self.vertices[1] + 5, self.vertices[2] - 5 - ((self.vertices[2] - self.vertices[0]) * 0.3), self.vertices[3] - 5, fill = "white", outline = ""))
            elif self.status == 1:
                if self.switchStatus == False:
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = self.colors[1], outline = self.colors[1]))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 5, self.vertices[1] + 5, self.vertices[0] + 5 + ((self.vertices[2] - self.vertices[0]) * 0.3), self.vertices[3] - 5, fill = "white", outline = ""))
                else:
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = self.colors[0], outline = self.colors[0]))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[2] - 5, self.vertices[1] + 5, self.vertices[2] - 5 - ((self.vertices[2] - self.vertices[0]) * 0.3), self.vertices[3] - 5, fill = "white", outline = ""))
            elif self.status == 2:
                if self.switchStatus == False:
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = self.colors[1], outline = self.colors[1]))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 5, self.vertices[1] + 5, self.vertices[0] + 5 + ((self.vertices[2] - self.vertices[0]) * 0.3), self.vertices[3] - 5, fill = "whitesmoke", outline = ""))
                else:
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = self.colors[0], outline = self.colors[0]))
                    self.cLabels.append(canvas.create_rectangle(self.vertices[2] - 5, self.vertices[1] + 5, self.vertices[2] - 5 - ((self.vertices[2] - self.vertices[0]) * 0.3), self.vertices[3] - 5, fill = "whitesmoke", outline = ""))
            self.gFlag = False
class guiO_slider_typeA:
    def __init__(self, xPos, yPos, width, height, horizontal = True, value = 50, bwConstant = 0.2, activationCallID = 0):
        self.vertices = [xPos, yPos, xPos + width - 1, yPos + height - 1]
        #auxParams: [1]: HorizontalMode, [2]: (Button Length) = (self.vertices[2] - self.vertices[0] - 10) * bwConstant, [3]: (Guide Length) = (self.vertices[2] - self.vertices[0] - 10), [4]: Last Clicked Button Vertex Position
        if horizontal == True: 
            self.auxParams = [horizontal, (self.vertices[2] - self.vertices[0] - 10) * bwConstant, (self.vertices[2] - self.vertices[0] - 10) * (1 - bwConstant), 0]
            self.buttonVertices = [self.vertices[0] + 5 + (self.auxParams[2] * value / 100), self.vertices[1] + 5, self.vertices[0] + 5 + (self.auxParams[2] * value / 100) + self.auxParams[1], self.vertices[3] - 5]
        else: 
            self.auxParams = [horizontal, (self.vertices[3] - self.vertices[1] - 10) * bwConstant, (self.vertices[3] - self.vertices[1] - 10) * (1 - bwConstant), 0]
            self.buttonVertices = [self.vertices[0] + 5, self.vertices[3] - 5 - (self.auxParams[2] * value / 100) - self.auxParams[1], self.vertices[2] - 5, self.vertices[3] - 5 - (self.auxParams[2] * value / 100)]
        self.value = value
        self.activationCallID = activationCallID
        self.status = 0
        self.cLabels = []
        self.gFlag = False
        self.objectClass = 1
    def update(self, mouseStat, keyStat):
        if self.status == 0:
            if ((self.vertices[0] <= mouseStat[1]) and (self.vertices[2] >= mouseStat[1])) and ((self.vertices[1] <= mouseStat[2]) and (self.vertices[3] >= mouseStat[2])):
                self.status = 1
                self.gFlag = True
        elif self.status == 1:
            if ((self.vertices[0] > mouseStat[1]) or (self.vertices[2] < mouseStat[1])) or ((self.vertices[1] > mouseStat[2]) or (self.vertices[3] < mouseStat[2])):
                self.status = 0
                self.gFlag = True
            elif ((self.buttonVertices[0] <= mouseStat[1]) and (self.buttonVertices[2] >= mouseStat[1])) and ((self.buttonVertices[1] <= mouseStat[2]) and (self.buttonVertices[3] >= mouseStat[2])):
                self.status = 2
                self.gFlag = True
            elif mouseStat[3] == True:
                if self.auxParams[0] == True:
                    self.value = (mouseStat[5] - (self.vertices[0] + 5 + self.auxParams[1] / 2)) / (self.vertices[2] - self.vertices[0] - 10 - self.auxParams[1]) * 100
                    if self.value > 100: self.value = 100
                    elif self.value < 0: self.value = 0
                    self.buttonVertices = [self.vertices[0] + 5 + (self.auxParams[2] * self.value / 100), self.vertices[1] + 5, self.vertices[0] + 5 + (self.auxParams[2] * self.value / 100) + self.auxParams[1], self.vertices[3] - 5]
                else:
                    self.value = ((self.vertices[3] - 5 - self.auxParams[1] / 2) - mouseStat[6]) / (self.vertices[3] - self.vertices[1] - 10 - self.auxParams[1]) * 100
                    if self.value > 100: self.value = 100
                    elif self.value < 0: self.value = 0
                    self.buttonVertices = [self.vertices[0] + 5, self.vertices[3] - 5 - (self.auxParams[2] * self.value / 100) - self.auxParams[1], self.vertices[2] - 5, self.vertices[3] - 5 - (self.auxParams[2] * self.value / 100)]
                self.gFlag = True
                return self.activationCallID
        elif self.status == 2:
            if ((self.buttonVertices[0] > mouseStat[1]) or (self.buttonVertices[2] < mouseStat[1])) or ((self.buttonVertices[1] > mouseStat[2]) or (self.buttonVertices[3] < mouseStat[2])):
                self.status = 1
                self.gFlag = True
            elif mouseStat[3] == True:
                if self.auxParams[0] == True: self.auxParams[3] = self.buttonVertices[0]
                else: self.auxParams[3] = self.buttonVertices[3]
                self.status = 3
                self.gFlag = True
        elif self.status == 3:
            if mouseStat[4] == True:
                self.status = 0
                self.gFlag = True
            else:
                if self.auxParams[0] == True:
                    self.value = (self.auxParams[3] + (mouseStat[1] - mouseStat[5]) - self.vertices[0] - 5) * 100 / self.auxParams[2]
                    if self.value > 100: self.value = 100
                    elif self.value < 0: self.value = 0
                    self.buttonVertices = [self.vertices[0] + 5 + (self.auxParams[2] * self.value / 100), self.vertices[1] + 5, self.vertices[0] + 5 + (self.auxParams[2] * self.value / 100) + self.auxParams[1], self.vertices[3] - 5]
                else:
                    self.value = - (self.auxParams[3] + (mouseStat[2] - mouseStat[6]) - self.vertices[3] + 5) * 100 / self.auxParams[2]
                    if self.value > 100: self.value = 100
                    elif self.value < 0: self.value = 0
                    self.buttonVertices = [self.vertices[0] + 5, self.vertices[3] - 5 - (self.auxParams[2] * self.value / 100) - self.auxParams[1], self.vertices[2] - 5, self.vertices[3] - 5 - (self.auxParams[2] * self.value / 100)]
                self.gFlag = True
                return self.activationCallID
        return 0
    def draw(self, canvas):
        if self.gFlag == True: 
            for i in range (len(self.cLabels)):
                canvas.delete(self.cLabels[i])
            self.cLabels.clear()
            if self.status == 0:
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = "white", outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.buttonVertices[0], self.buttonVertices[1], self.buttonVertices[2], self.buttonVertices[3], fill = "darkgrey", outline = "darkgrey"))
            elif self.status == 1:
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "white", outline = "white"))
                self.cLabels.append(canvas.create_rectangle(self.buttonVertices[0], self.buttonVertices[1], self.buttonVertices[2], self.buttonVertices[3], fill = "darkgrey", outline = "darkgrey"))
            elif self.status == 2:
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "white", outline = "white"))
                self.cLabels.append(canvas.create_rectangle(self.buttonVertices[0], self.buttonVertices[1], self.buttonVertices[2], self.buttonVertices[3], fill = "darkgrey", outline = COLOR_HIGHLIGHT))
            elif self.status == 3:
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "white", outline = "white"))
                self.cLabels.append(canvas.create_rectangle(self.buttonVertices[0], self.buttonVertices[1], self.buttonVertices[2], self.buttonVertices[3], fill = "dimgrey", outline = COLOR_HIGHLIGHT))
            #self.cLabels.append(canvas.create_text(self.vertices[0] + (self.vertices[2] - self.vertices[0]) / 2, self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2, text = self.value, anchor = "center"))
            self.gFlag = False

class guiO_textInputBox_typeA:
    def __init__(self, xPos, yPos, width, height, activationCallID = 0):
        self.vertices = [xPos, yPos, xPos + width - 1, yPos + height - 1]
        #textInfo: [0]: Text, [1]: TextFont, [2]: TextSize, [3]: TextPixelWidth, [4]: Frame Position 1, [5]: Frame Position 2
        self.textInfo = ["", "Courier", height - 15, (height - 15) * 0.8005, 0, 0]
        self.textInfo[5] = self.textInfo[4] + round((width - 10) / self.textInfo[3] - 1)
        if self.textInfo[5] > len(self.textInfo[0]): self.textInfo[5] = len(self.textInfo[0])
        #cursor: [0]: Insert Mode [1]: Relative Cursor Position 1, [2]: Relative Cursor Position 2, [3]: Absolute Cursor Position 1, [4]: Absolute Cursor Position 2, [5]: Cursor Show, [6]: Cursor Timer 0, [7]: Cursor Timer 1
        self.cursor = [0, 0, 0, 0, 0, 0, time.time(), 0]

        self.activationCallID = activationCallID
        self.status = 0
        self.cLabels = []
        self.gFlag = False
        self.objectClass = 1
        

    def update(self, mouseStat, keyStat):
        if self.status == 0: #Default Mode
            if ((self.vertices[0] <= mouseStat[1]) and (self.vertices[2] >= mouseStat[1])) and ((self.vertices[1] <= mouseStat[2]) and (self.vertices[3] >= mouseStat[2])):
                self.status = 1
                self.gFlag = True
        if self.status == 1: #Hovered Mode
            if ((self.vertices[0] > mouseStat[1]) or (self.vertices[2] < mouseStat[1])) or ((self.vertices[1] > mouseStat[2]) or (self.vertices[3] < mouseStat[2])):
                self.status = 0
                self.gFlag = True
            elif mouseStat[3] == True:
                self.cursor[1] = round((mouseStat[5] - (self.vertices[0] + 5)) / self.textInfo[3])
                if self.cursor[1] > (self.textInfo[5] - self.textInfo[4] + 1): self.cursor[1] = (self.textInfo[5] - self.textInfo[4] + 1)
                if self.cursor[1] > len(self.textInfo[0]) - self.textInfo[4]: self.cursor[1] = len(self.textInfo[0]) - self.textInfo[4]
                self.cursor[2] = self.cursor[1]
                self.cursor[3] = self.textInfo[4] + self.cursor[1]
                self.cursor[4] = self.textInfo[4] + self.cursor[2]
                self.cursor[5] = True
                self.status = 2
                self.gFlag = True
        if self.status == 2: #Clicked Mode
            if mouseStat[4] == True:
                self.status = 3
                self.gFlag = True
            else:
                if mouseStat[1] < self.vertices[0] + 5: #Moving towards LEFT
                    self.cursor[1] = 0
                    if self.textInfo[4] > 0:
                        self.textInfo[4] -= 1
                        self.textInfo[5] -= 1
                        self.cursor[3] = self.textInfo[4] + self.cursor[1]
                        if (self.cursor[2] < self.textInfo[5] - self.textInfo[4] + 1) and (self.cursor[3] < self.cursor[4]): self.cursor[2] += 1
                elif mouseStat[1] > self.vertices[2] - 5: #Moving towards RIGHT
                    self.cursor[1] = self.textInfo[5] - self.textInfo[4] + 1
                    if self.textInfo[5] < len(self.textInfo[0]) - 1:
                        self.textInfo[4] += 1
                        self.textInfo[5] += 1
                        self.cursor[3] = self.textInfo[4] + self.cursor[1]
                        if self.cursor[2] > 0 and (self.cursor[3] > self.cursor[4]): self.cursor[2] -= 1
                else: #Within the BOX
                    self.cursor[1] = round((mouseStat[1] - (self.vertices[0] + 5)) / self.textInfo[3])
                    if self.cursor[1] > (self.textInfo[5] - self.textInfo[4] + 1): self.cursor[1] = (self.textInfo[5] - self.textInfo[4] + 1)
                    if self.cursor[1] > len(self.textInfo[0]) - self.textInfo[4]: self.cursor[1] = len(self.textInfo[0]) - self.textInfo[4]
                    self.cursor[3] = self.textInfo[4] + self.cursor[1]
            self.gFlag = True
        if self.status == 3: #Reading Mode
            if mouseStat[3] == True:
                if ((self.vertices[0] > mouseStat[5]) or (self.vertices[2] < mouseStat[5])) or ((self.vertices[1] > mouseStat[6]) or (self.vertices[3] < mouseStat[6])):
                    self.status = 0
                    self.gFlag = True
                else:
                    self.cursor[1] = round((mouseStat[5] - (self.vertices[0] + 5)) / self.textInfo[3])
                    if self.cursor[1] > (self.textInfo[5] - self.textInfo[4] + 1): self.cursor[1] = (self.textInfo[5] - self.textInfo[4] + 1)
                    if self.cursor[1] > len(self.textInfo[0]) - self.textInfo[4]: self.cursor[1] = len(self.textInfo[0]) - self.textInfo[4]
                    self.cursor[2] = self.cursor[1]
                    self.cursor[3] = self.textInfo[4] + self.cursor[1]
                    self.cursor[4] = self.textInfo[4] + self.cursor[2]
                    self.status = 2
                    self.cursor[5] = True
                    self.gFlag = True
            elif keyStat[0]:
                if keyStat[2] == 'INSERT': return 0
                elif keyStat[2] == 'LEFT':
                    if self.cursor[1] == 0:
                        if self.textInfo[4] > 0:
                            self.textInfo[4] -= 1
                            self.textInfo[5] -= 1
                            self.cursor[3] = self.textInfo[4] + self.cursor[1]
                            self.cursor[4] = self.textInfo[4] + self.cursor[2]
                    else:
                        self.cursor[1] -= 1
                        self.cursor[2] = self.cursor[1]
                        self.cursor[3] = self.textInfo[4] + self.cursor[1]
                        self.cursor[4] = self.textInfo[4] + self.cursor[2]
                    self.cursor[5] = True
                    self.gFlag = True
                elif keyStat[2] == 'UP': return 0
                elif keyStat[2] == 'RIGHT':
                    if self.cursor[1] == self.textInfo[5] - self.textInfo[4] + 1:
                        if self.textInfo[5] < len(self.textInfo[0]) - 1:
                            self.textInfo[4] += 1
                            self.textInfo[5] += 1
                            self.cursor[3] = self.textInfo[4] + self.cursor[1]
                            self.cursor[4] = self.textInfo[4] + self.cursor[2]
                    else:
                        if self.cursor[1] < len(self.textInfo[0]) - self.textInfo[4]: self.cursor[1] += 1
                        self.cursor[2] = self.cursor[1]
                        self.cursor[3] = self.textInfo[4] + self.cursor[1]
                        self.cursor[4] = self.textInfo[4] + self.cursor[2]
                    self.cursor[5] = True
                    self.gFlag = True
                elif keyStat[2] == 'DOWN': return 0
                elif keyStat[2] == 'SHIFTLEFT':
                    if self.cursor[1] == 0:
                        if self.textInfo[4] > 0:
                            self.textInfo[4] -= 1
                            self.textInfo[5] -= 1
                            if (self.cursor[2] < self.textInfo[5] - self.textInfo[4] + 1) and (self.cursor[3] <= self.cursor[4]): self.cursor[2] += 1
                            self.cursor[3] = self.textInfo[4] + self.cursor[1]
                    else:
                        self.cursor[1] -= 1
                        self.cursor[3] = self.textInfo[4] + self.cursor[1]
                    self.cursor[5] = True
                    self.gFlag = True
                elif keyStat[2] == 'SHIFTUP': return 0
                elif keyStat[2] == 'SHIFTRIGHT':
                    if self.cursor[1] == self.textInfo[5] - self.textInfo[4] + 1:
                        if self.textInfo[5] < len(self.textInfo[0]) - 1:
                            self.textInfo[4] += 1
                            self.textInfo[5] += 1
                            if self.cursor[2] > 0 and (self.cursor[3] >= self.cursor[4]): self.cursor[2] -= 1
                            self.cursor[3] = self.textInfo[4] + self.cursor[1]
                    else:
                        if self.cursor[1] < len(self.textInfo[0]) - self.textInfo[4]: self.cursor[1] += 1
                        self.cursor[3] = self.textInfo[4] + self.cursor[1]
                    self.cursor[5] = True
                    self.gFlag = True
                elif keyStat[2] == 'SHIFTDOWN': return 0
                elif keyStat[2] == 'BACKSPACE':
                    if self.cursor[1] > self.cursor[2]: 
                        tempV = self.cursor[1]
                        self.cursor[1] = self.cursor[2]
                        self.cursor[2] = tempV
                    if self.cursor[3] > self.cursor[4]: 
                        tempV = self.cursor[3]
                        self.cursor[3] = self.cursor[4]
                        self.cursor[4] = tempV
                    tempS = list(self.textInfo[0])
                    if self.cursor[4] > 0:
                        if self.cursor[3] == self.cursor[4]:
                            del tempS[self.cursor[3] - 1]
                            if self.cursor[1] > 0:
                                self.cursor[1] -= 1
                                self.cursor[2] = self.cursor[1]
                                self.cursor[3] = self.textInfo[4] + self.cursor[1]
                                self.cursor[4] = self.textInfo[4] + self.cursor[2]
                            else:
                                if len(self.textInfo[0]) < self.textInfo[5]:
                                    self.textInfo[4] -= 1
                                    self.textInfo[5] -= 1
                                self.cursor[3] -= 1
                                self.cursor[4] -= 1
                        else:
                            del tempS[self.cursor[3]:self.cursor[4]]
                            self.cursor[2] = self.cursor[1]
                            self.cursor[3] = self.textInfo[4] + self.cursor[1]
                            self.cursor[4] = self.textInfo[4] + self.cursor[2]
                    self.textInfo[0] = ''.join(tempS)
                    self.gFlag = True
                    return self.activationCallID
                else: #ADD CHARACTER
                    if self.cursor[1] > self.cursor[2]: 
                        tempV = self.cursor[1]
                        self.cursor[1] = self.cursor[2]
                        self.cursor[2] = tempV
                    if self.cursor[3] > self.cursor[4]: 
                        tempV = self.cursor[3]
                        self.cursor[3] = self.cursor[4]
                        self.cursor[4] = tempV
                    tempS = list(self.textInfo[0])
                    if self.cursor[4] >= 0:
                        if self.cursor[3] == self.cursor[4]:
                            tempS.insert(self.cursor[4], keyStat[2])
                            if self.cursor[1] <= self.textInfo[5] - self.textInfo[4]:
                                self.cursor[1] += 1
                                self.cursor[2] = self.cursor[1]
                                self.cursor[3] = self.textInfo[4] + self.cursor[1]
                                self.cursor[4] = self.textInfo[4] + self.cursor[2]
                            else:
                                self.textInfo[4] += 1
                                self.textInfo[5] += 1
                                self.cursor[3] += 1
                                self.cursor[4] += 1
                            if self.textInfo[5] - self.textInfo[4] < round(((self.vertices[2] - self.vertices[0]) - 10) / self.textInfo[3] - 1): self.textInfo[5] += 1
                        else:
                            del tempS[self.cursor[3]:self.cursor[4]]
                            tempS.insert(self.cursor[3], keyStat[2])
                            self.cursor[1] += 1
                            self.cursor[2] = self.cursor[1]
                            self.cursor[3] = self.textInfo[4] + self.cursor[1]
                            self.cursor[4] = self.textInfo[4] + self.cursor[2]
                    self.textInfo[0] = ''.join(tempS)
                    self.gFlag = True
                    return self.activationCallID
        currentTime = time.time()
        self.cursor[7] += (currentTime - self.cursor[6]) * 1000
        self.cursor[6] = currentTime
        if self.cursor[7] > 500:
            self.cursor[7] = 0
            self.cursor[5] = not self.cursor[5]
            self.gFlag = True

        return 0

    def draw(self, canvas):
        if self.gFlag == True: 
            for i in range (len(self.cLabels)):
                canvas.delete(self.cLabels[i])
            self.cLabels.clear()
            if self.status == 0: #Default Mode
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = "white", outline = "silver"))
                self.cLabels.append(canvas.create_text(self.vertices[0] + 5, self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2, text = self.textInfo[0][self.textInfo[4]:self.textInfo[5]+1], font = (self.textInfo[1], self.textInfo[2]), fill = "black", anchor = "w"))
            if self.status == 1: #Hovered Mode
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "white", outline = "white"))
                self.cLabels.append(canvas.create_text(self.vertices[0] + 5, self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2, text = self.textInfo[0][self.textInfo[4]:self.textInfo[5]+1], font = (self.textInfo[1], self.textInfo[2]), fill = "black", anchor = "w"))
            if self.status == 2: #Clicked Mode
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "white", outline = "white"))
                if self.cursor[1] != self.cursor[2]: self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 5 + self.textInfo[3] * self.cursor[1], self.vertices[1] + 5, self.vertices[0] + 5 + self.textInfo[3] * self.cursor[2], self.vertices[3] - 5, fill = "lightskyblue", outline = "lightskyblue"))
                if self.cursor[5] == True: self.cLabels.append(canvas.create_line(self.vertices[0] + 5 + self.cursor[1] * self.textInfo[3], self.vertices[1] + 5, self.vertices[0] + 5 + self.cursor[1] * self.textInfo[3], self.vertices[3] - 5, fill = "black"))
                self.cLabels.append(canvas.create_text(self.vertices[0] + 5, self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2, text = self.textInfo[0][self.textInfo[4]:self.textInfo[5]+1], font = (self.textInfo[1], self.textInfo[2]), fill = "black", anchor = "w"))
            if self.status == 3: #Reading Mode
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = COLOR_HIGHLIGHT, outline = "silver"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = "white", outline = "white"))
                if self.cursor[1] != self.cursor[2]: self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 5 + self.textInfo[3] * self.cursor[1], self.vertices[1] + 5, self.vertices[0] + 5 + self.textInfo[3] * self.cursor[2], self.vertices[3] - 5, fill = "lightskyblue", outline = "lightskyblue"))
                if self.cursor[5] == True: self.cLabels.append(canvas.create_line(self.vertices[0] + 5 + self.cursor[1] * self.textInfo[3], self.vertices[1] + 5, self.vertices[0] + 5 + self.cursor[1] * self.textInfo[3], self.vertices[3] - 5, fill = "black"))
                self.cLabels.append(canvas.create_text(self.vertices[0] + 5, self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2, text = self.textInfo[0][self.textInfo[4]:self.textInfo[5]+1], font = (self.textInfo[1], self.textInfo[2]), fill = "black", anchor = "w"))
                
            #self.cLabels.append(canvas.create_text(self.vertices[0] + 5, self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2 + 100, text = self.textInfo, font = (self.textInfo[1], 12), fill = "black", anchor = "w"))
            #self.cLabels.append(canvas.create_text(self.vertices[0] + 5, self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2 + 150, text = self.cursor, font = (self.textInfo[1], 12), fill = "black", anchor = "w"))
                
            self.gFlag = False

class guiO_ImageBox_typeA:
    def __init__(self, xPos, yPos, width, height):
        self.vertices = [xPos, yPos, xPos + width - 1, yPos + height - 1, width, height]
        if self.vertices[4] < 100: 
            self.vertices[4] = 100
            self.vertices[2] = self.vertices[0] + 99
        if self.vertices[5] < 100: 
            self.vertices[5] = 100
            self.vertices[3] = self.vertices[1] + 99
        self.imageBox = [self.vertices[0] + 5, self.vertices[1] + 5, self.vertices[2] - 15, self.vertices[3] - 15, 0, 0]
        self.imageBox[4] = self.imageBox[2] - self.imageBox[0] + 1
        self.imageBox[5] = self.imageBox[3] - self.imageBox[1] + 1
        
        self.img = Image.open(os.path.join(os.path.dirname(__file__), "testImage.png"))

        self.frame = [0, 0, self.img.size[0], self.img.size[1]]

        self.cropPos = [0, 0]

        cropped = self.img.crop((self.frame[0], self.frame[1], self.frame[0] + self.frame[2], self.frame[1] + self.frame[3])).resize((self.imageBox[4], self.imageBox[5]))
        cropped.save(os.path.join(os.path.dirname(__file__), "newImage.png"))
        self.imgToShow = ImageTk.PhotoImage(file = os.path.join(os.path.dirname(__file__), "newImage.png"))

        self.temp = []
        
        self.status = 0
        self.cLabels = []
        self.gFlag = False
        self.objectClass = 1

    def update(self, mouseStat, keyStat):
        temp = False

        if keyStat[0] == True:
            if keyStat[2] == "LEFT":
                if self.frame[0] > 0: self.frame[0] -= 10
                temp = True
            elif keyStat[2] == "RIGHT":
                if self.frame[0] + self.frame[2] < self.img.size[0]: self.frame[0] += 10
                temp = True
            elif keyStat[2] == "UP":
                if self.frame[1] > 0: self.frame[1] -= 10
                temp = True
            elif keyStat[2] == "DOWN":
                if self.frame[1] + self.frame[3] < self.img.size[1]: self.frame[1] += 10
                temp = True
        if mouseStat[11] == -1:
            self.frame[2] -= 30
            self.frame[3] -= 30
            if self.frame[2] < 0: 
                self.frame[2] = 0
                self.frame[3] = 0
            temp = True
        elif mouseStat[11] == 1:
            self.frame[2] += 30
            self.frame[3] += 30
            if self.frame[2] > self.img.size[0]:
                self.frame[2] = self.img.size[0]
                self.frame[3] = self.img.size[0]
            temp = True
        
        if temp == True:
            cropped = self.img.crop((self.frame[0], self.frame[1], self.frame[0] + self.frame[2], self.frame[1] + self.frame[3])).resize((self.imageBox[4], self.imageBox[5]))
            cropped.save(os.path.join(os.path.dirname(__file__), "newImage.png"))
            self.imgToShow = ImageTk.PhotoImage(file = "newImage.png")
            self.gFlag = True
            print(cropped.size)

            print(self.frame)
        

    def draw(self, canvas):
        if self.gFlag == True:
            for i in range (len(self.cLabels)): canvas.delete(self.cLabels[i])
            self.cLabels.clear()
            self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = "lightgrey", outline = ""))
            self.cLabels.append(canvas.create_image(self.imageBox[0], self.imageBox[1], image = self.imgToShow, anchor = "nw"))
            canvas.update()
            self.gFlag = False
            print("DRAWN")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#   PASSIVE OBJECTS -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
class guiO_rectangle:
    def __init__(self, xPos, yPos, width, height, color = "darkgrey", outline = ""):
        self.vertices = [xPos, yPos, xPos + width - 1, yPos + height - 1]
        self.color = color
        self.outline = outline
        self.cLabel = 0
        self.gFlag = False
        self.objectClass = 0
    def draw(self, canvas):
        if self.gFlag == True:
            canvas.delete(self.cLabel)
            self.cLabel = canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = self.color, outline = self.outline)
            self.gFlag = False
class guiO_line:
    def __init__(self, xPos, yPos, xLen, yLen, color = "darkgrey", width = 1):
        self.vertices = [xPos, yPos, xPos + xLen - 1, yPos + yLen - 1]
        self.color = color
        self.width = width
        self.cLabel = 0
        self.gFlag = False
        self.objectClass = 0
    def draw(self, canvas):
        if self.gFlag == True:
            canvas.delete(self.cLabel)
            self.cLabel = canvas.create_line(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = self.color, width = self.width)
            self.gFlag = False
class guiO_text_typeA:
    def __init__(self, xPos, yPos, width, height, text, fontType = "Times New Roman", fontSize = "12", fontWeight = "bold", fontColor = "black", allign = "center", showBox = True, boxColor = ("whitesmoke", "")):
        self.vertices = [xPos, yPos, xPos + width - 1, yPos + height - 1]
        self.textInfo = [text, fontType, fontSize, fontWeight, fontColor, allign]
        self.showBox = showBox
        self.boxColor = boxColor
        self.cLabels = []
        self.gFlag = False
        self.objectClass = 0
    def draw(self, canvas):
        if self.gFlag == True:
            for i in range (len(self.cLabels)): canvas.delete(self.cLabels[i])
            self.cLabels.clear()
            if self.showBox == True:
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = self.boxColor[0], outline = self.boxColor[1]))
            self.cLabels.append(canvas.create_text(self.vertices[0] + (self.vertices[2] - self.vertices[0]) / 2, 
                                                   self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2, 
                                                   text = self.textInfo[0], font = (self.textInfo[1], self.textInfo[2], self.textInfo[3]), fill = self.textInfo[4], anchor = self.textInfo[5]))
            self.gFlag = False
class guiO_indicator_binary_typeA:
    def __init__(self, xPos, yPos, size, value = False, color = ("lightgreen", "tomato")):
        self.vertices  = [xPos, yPos, xPos + size - 1, yPos + size - 1]
        self.value = value
        self.color = color
        self.cLabels = []
        self.gFlag = False
        self.objectClass = 0
    def draw(self, canvas):
        if self.gFlag == True:
            for i in range (len(self.cLabels)): canvas.delete(self.cLabels[i])
            self.cLabels.clear()
            if self.value == True:
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = "white", outline = "black"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = self.color[0], outline = self.color[0]))
            else:
                self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = "white", outline = "black"))
                self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[2] - 2, self.vertices[3] - 2, fill = self.color[1], outline = self.color[1]))
            self.gFlag = False
class guiO_gaugeBar_typeA:
    def __init__(self, xPos, yPos, width, height, value = 0, color = "silver", showPerc = True, horizontal = True):
        self.vertices = [xPos, yPos, xPos + width - 1, yPos + height - 1]
        self.value = value
        self.color = color
        self.showPerc = showPerc
        self.horizontal = horizontal
        self.cLabels = []
        self.gFlag = False
        self.objectClass = 0
    def draw(self, canvas):
        if self.gFlag == True:
            for i in range (len(self.cLabels)): canvas.delete(self.cLabels[i])
            self.cLabels.clear()
            self.cLabels.append(canvas.create_rectangle(self.vertices[0], self.vertices[1], self.vertices[2], self.vertices[3], fill = "white", outline = "black"))
            if self.horizontal == True:
                if self.value > 0: self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[1] + 2, self.vertices[0] + 2 + ((self.vertices[2] - self.vertices[0] - 4) * self.value / 100), self.vertices[3] - 2, fill = self.color, outline = self.color))
                if self.showPerc == True: self.cLabels.append(canvas.create_text(self.vertices[0] + (self.vertices[2] - self.vertices[0]) / 2, self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2, text = int(self.value), font = ("Times New Roman", int((self.vertices[3] - self.vertices[1]) * 0.5), "bold"), fill = "black", anchor = "center"))
            else:
                if self.value > 0: self.cLabels.append(canvas.create_rectangle(self.vertices[0] + 2, self.vertices[3] - 2, self.vertices[2] - 2, self.vertices[3] - 2 - ((self.vertices[3] - self.vertices[1] - 4) * self.value / 100), fill = self.color, outline = self.color))
                if self.showPerc == True: self.cLabels.append(canvas.create_text(self.vertices[0] + (self.vertices[2] - self.vertices[0]) / 2, self.vertices[1] + (self.vertices[3] - self.vertices[1]) / 2, text = int(self.value), font = ("Times New Roman", int((self.vertices[2] - self.vertices[0]) * 0.4), "bold"), fill = "black", anchor = "center"))
            self.gFlag = False
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


