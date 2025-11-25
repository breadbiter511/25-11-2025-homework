import cv2

image1 = cv2.imread("Bicycle.jpg",cv2.IMREAD_COLOR)
startingpoint = (60,10)
endingpoint = (110,50)
color = (254,28,75)
font = cv2.FONT_HERSHEY_SIMPLEX
fontscale = 1
thickness = 10
finalimage = cv2.rectangle(image1,startingpoint,endingpoint,color,thickness)
finalimage = cv2.rectangle(image1,(5,180),(100,60),color,thickness)
finalimage = cv2.putText(image1,"seat",(10,20),font,fontscale,thickness,cv2.LINE_4)
finalimage = cv2.putText(image1,"wheel",(110,120),font,fontscale,thickness,cv2.LINE_4)



cv2.imshow("finalimage",finalimage)
cv2.waitKey(0)