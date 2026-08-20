import cv2

face_cascade=cv2.CascadeClassClassifier(cv2.data.harcascades + "harrcascade_frontalface_default.xml")

smile_cascade=cv2.CascadeClassifier(cv2.data.haarcascades + "harrcascade_smile.xml")

cap=cv2.VideoCapture(0)

while True:
    ret,frame=cap.read()

    if not ret:
        print("could not access camera")
        break
    gary = cv2.cvtColor(frame,cv2.Color_BGR2GRAY)

    faces=face_cascade.detectMultiScale(gary,scaleFactor=1.3,miniNeighbors=2)
    for(x,y,w,h) in faces: 
     