import cv2
import winsound
webcam= cv2.videocapture(0)
while True:
    _,im1 = webcam.read()
    _,im2 = webcam.read()
    diff= cv2.absdiff(_,im1,_,im2)
    cv2.imshow("Security camera",diff)
    if cv2.waitKey(10) == 27:
        break
    webcam.release()
    cv2.destroyAllWindows()