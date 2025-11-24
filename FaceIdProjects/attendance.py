import cv2
import numpy as np
import face_recognition
import os

path = "ImgAttendance"
images = []
classNames = []
myList = os.listdir(path)
print(myList)
for cl in myList:
    if cl == '.DS_Store':
        continue
    currImg = cv2.imread(f'{path}/{cl}')
    images.append(currImg)
    classNames.append(os.path.splitext(cl)[0])
print(classNames)

def findEncodings(images):
    encodeList = []
    for img in images:
        img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
        encode = face_recognition.face_encodings(img)[0]
        encodeList.append(encode)
    return encodeList

encodeListKnow = findEncodings(images)
print('Encoding Complete')

cap = cv2.VideoCapture(0)
while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    imgS = cv2.resize(img, (0, 0), None, 0.25, 0.25)
    imgS = cv2.cvtColor(imgS, cv2.COLOR_BGR2RGB)
    
    faceCurrFrame = face_recognition.face_locations(imgS)
    encodeCurrFrame = face_recognition.face_encodings(imgS, faceCurrFrame)
    
    for encodeFace, faceLoc in zip(encodeCurrFrame, faceCurrFrame):
        matches = face_recognition.compare_faces(encodeListKnow, encodeFace)
        faceDis = face_recognition.face_distance(encodeListKnow, encodeFace)
        print(faceDis)   
        matchIndex = np.argmin(faceDis)
        
        if matches[matchIndex] and faceDis[matchIndex] < 0.45:
            #define
            name = classNames[matchIndex].upper()
            y1, x2, y2, x1 = faceLoc
            y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.rectangle(img, (x1, y2 - 35), (x2, y2), (0, 255, 0), cv2.FILLED)
            cv2.putText(img, name, (x1 + 6, y2 - 6), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)
        else:
            #unknow
            y1, x2, y2, x1 = faceLoc
            y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 0, 255), 2)
            cv2.putText(img, "Unknown", (x1 + 6, y2 - 6), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2)
    cv2.imshow('Webcam', img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
cap.release()
cv2.destroyAllWindows()
# faceLoc25 = face_recognition.face_locations(imgMessi25)[0]
# encodeMessi25 = face_recognition.face_encodings(imgMessi25)[0]
# cv2.rectangle(imgMessi25, (faceLoc25[3], faceLoc25[0]), (faceLoc25[1], faceLoc25[2]), (255, 0, 255), 2)

# faceLoc15 = face_recognition.face_locations(imgMessi15)[0]
# encodeMessi15 = face_recognition.face_encodings(imgMessi15)[0]
# cv2.rectangle(imgMessi15, (faceLoc15[3], faceLoc15[0]), (faceLoc15[1], faceLoc15[2]), (255, 0, 255), 2)

# #compare
# result = face_recognition.compare_faces([encodeMessi25], encodeMessi15)
# faceDis = face_recognition.face_distance([encodeMessi25], encodeMessi15)