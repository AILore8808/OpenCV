import cv2
from utils import get_limits
from PIL import Image

green = [0, 255, 0]  # Yellow in BGR color space

camera = cv2.VideoCapture('rtsp://192.168.31.100:554/live/av0')

while True:
    ret, frame = camera.read()
    if not ret:
        print("Failed to grab frame.")
        break

    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lowerLimit, upperLimit = get_limits(color=green)

    mask = cv2.inRange(hsvImage, lowerLimit, upperLimit)
    mask_ = Image.fromarray(mask)

    bbox = mask_.getbbox() ## creating a bounding box

    if bbox is not None:
        x1, y1, x2, y2 = bbox
        frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 255), 5)

    # Apply mask to original frame
    result = cv2.bitwise_and(frame, frame, mask=mask)

    # Show original frame and mask


    cv2.imshow('frame', mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

# import cv2
# import numpy as np
#
# camera = cv2.VideoCapture('rtsp://192.168.31.100:554/live/av0')
#
# # Define HSV range for white
# lower_white = np.array([0, 0, 200], dtype=np.uint8)
# upper_white = np.array([180, 30, 255], dtype=np.uint8)
#
# while True:
#     ret, frame = camera.read()
#     if not ret:
#         print("Failed to grab frame.")
#         break
#
#     hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
#
#     mask = cv2.inRange(hsvImage, lower_white, upper_white)
#     result = cv2.bitwise_and(frame, frame, mask=mask)
#
#     cv2.imshow('Original Frame', frame)
#     cv2.imshow('White Masked Output', result)
#     cv2.imshow('Mask Only', mask)
#
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
#
# camera.release()
# cv2.destroyAllWindows()