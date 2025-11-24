import cv2
import face_recognition
import numpy as np

imgMessi25 = face_recognition.load_image_file('ImageBasics/messi2025.jpeg')
imgMessi25 = cv2.cvtColor(imgMessi25, cv2.COLOR_BGR2RGB)
imgMessi15 = face_recognition.load_image_file('ImageBasics/ronaldo.jpg')
imgMessi15 = cv2.cvtColor(imgMessi15, cv2.COLOR_BGR2RGB)

faceLoc25 = face_recognition.face_locations(imgMessi25)[0]
encodeMessi25 = face_recognition.face_encodings(imgMessi25)[0]
cv2.rectangle(imgMessi25, (faceLoc25[3], faceLoc25[0]), (faceLoc25[1], faceLoc25[2]), (255, 0, 255), 2)

faceLoc15 = face_recognition.face_locations(imgMessi15)[0]
encodeMessi15 = face_recognition.face_encodings(imgMessi15)[0]
cv2.rectangle(imgMessi15, (faceLoc15[3], faceLoc15[0]), (faceLoc15[1], faceLoc15[2]), (255, 0, 255), 2)

#compare
result = face_recognition.compare_faces([encodeMessi25], encodeMessi15)
faceDis = face_recognition.face_distance([encodeMessi25], encodeMessi15)

print(result, faceDis)

cv2.putText(imgMessi15, f'{result[0]} {round(faceDis[0], 2)}', (50, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2)

cv2.imshow('Messi at 2025', imgMessi25)
cv2.imshow('Messi at 2015', imgMessi15)
cv2.waitKey(0)