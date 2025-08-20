import cv2 
import numpy as np
import HandTrackingModule as htm
import time 
import os 
from PIL import Image, ImageOps


wcam,hcam=640,480
pTime=0
cap=cv2.VideoCapture(0)
cap.set(3, wcam)
cap.set(4,hcam)


detector =htm.handDetector(detectionconf=0.7)




while True:
        
        
    success,img=cap.read()

    img=detector.findhands(img)
    lmList=detector.findpostion(img,draw=False)
  

    tipIds = [4, 8, 12, 16, 20]  # Thumb, Index, Middle, Ring, Pinky
    fingers_up = []

    if len(lmList) != 0:



        

        # Thumb: special check (x-axis, not y-axis)
      if lmList[4][1] > lmList[3][1]:
           fingers_up.append(1)
      else:
           fingers_up.append(0)
      


    # Other fingers (y-axis)
      for id in [8, 12, 16, 20]:
          if lmList[id][2] < lmList[id - 2][2]:
              fingers_up.append(1)
          else:
              fingers_up.append(0)

      print("Fingers up:", fingers_up)
      print("Detected number:", sum(fingers_up))



    



    cTime =time.time()
    fps=1 / (cTime-pTime)
    pTime=cTime
    cv2.putText(img, f'FPS: {int(fps)}',(400,70),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),3)
    cv2.putText(img, f'number: {sum(fingers_up)}',(400,30),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),3)







    cv2.imshow("image", img)
    cv2.waitKey(1)