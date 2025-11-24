import cv2
import os
import time
import handTracking as ht

wCam, hCam= 640, 480

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

path = "fingerImg"
myList = os.listdir(path)
print(myList)
overlayList = []
myList.sort()
for imPath in myList:
    if imPath.startswith('.'):
        continue
    image = cv2.imread(f'{path}/{imPath}')
    #print(f'{path}/{imPath}')
    if image is not None:
        image = cv2.resize(image, (200,200))
        overlayList.append(image)
    
print(len(overlayList))    
pTime = 0

detector = ht.handDetector(detectionCon = 0.75)
tipIds = [4, 8, 12, 16, 20]


while True:
    succes, img = cap.read()
    if not succes:
        break
    img = cv2.flip(img, 1)
    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw=False)
    #thumb
    if len(lmList) != 0:
        fingers = []
        if lmList[tipIds[0]][1] < lmList[tipIds[0] - 1][1]:
            fingers.append(1)
        else:
            fingers.append(0)
    #4 fingers left   
        for id in range(1, 5):
                if lmList[tipIds[id]][2] < lmList[tipIds[id] -3][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)
    
        totalFingers = fingers.count(1)
        if totalFingers > 0 and totalFingers <= len(overlayList):
                h, w, c = overlayList[totalFingers - 1].shape
                img[0:h, 0:w] = overlayList[totalFingers - 1]
        cv2.rectangle(img, (20, 225), (170, 425), (0, 255, 0), cv2.FILLED)
        cv2.putText(img, str(totalFingers), (45, 375), cv2.FONT_HERSHEY_PLAIN, 10, (255, 0, 0), 11)
    
    cTime = time.time()    
    fps = 1/(cTime - pTime)
    pTime = cTime
    
    cv2.putText(img, f'FPS: {int(fps)}', (550, 20), cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (255, 0, 0), 1)    

    #img[0:200, 0:200] = overlayList[0]
    cv2.imshow("fingerCounterDemo", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()