import cv2
import numpy as np

def filterapplication(image, filtertype):
    img = image.copy()
    if filtertype == "redtint":
        img[:, :, 1] = img[:, :, 0] = 0
    elif filtertype == "greentint":
        img[:, :, 0] = img[:, :, 2] = 0
    elif filtertype == "bluetint":
        img[:, :, 1] = img[:, :, 2] = 0
    elif filtertype == "sobel":
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        sx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize = 3)
        sy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize = 3)
        sob = cv2.bitwise_or(sx.astype("uint8"), sy.astype("uint8"))
        img = cv2.cvtColor(sob, cv2.COLOR_GRAY2BGR)
    elif filtertype == "canny":
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        can = cv2.Canny(gray, 100, 200)
        img = cv2.cvtColor(can, cv2.COLOR_GRAY2BGR)
    elif filtertype == "cartoon":
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray = cv2.medianBlur(gray, 5)
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
        colour = cv2.bilateralFilter(img, 9, 300, 300)
        img = cv2.bitwise_and(colour, colour, mask = edges)
    return img

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Camera not found")
        return
    filtertype = "original"
    print("keys:\nr = Red\ng = Green\nb = Blue\ns = Sobel\nc = Canny\nt = Cartoon\ne = Exit")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Frames not recieved")
            break
        var = filterapplication(frame, filtertype)
        cv2.imshow("filter", var)
        key = cv2.waitKey(1)&0xFF
        if key == ord("r"):
            filtertype = "redtint"
        elif key == ord("b"):
            filtertype = "bluetint"
        elif key == ord("g"):
            filtertype = "greentint"
        elif key == ord("s"):
            filtertype = "sobel"
        elif key == ord("c"):
            filtertype = "canny"
        elif key == ord("t"):
            filtertype = "cartoon"
        elif key == ord("e"):
            break
    cap.release()
    cv2.destroyAllWindows()
main()        
