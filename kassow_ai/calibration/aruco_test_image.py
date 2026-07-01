import cv2

image = cv2.imread("aruco_marker_0.png")

aruco_dict = cv2.aruco.getPredefinedDictionary(
    cv2.aruco.DICT_4X4_50
)

detector = cv2.aruco.ArucoDetector(
    aruco_dict,
    cv2.aruco.DetectorParameters()
)

corners, ids, rejected = detector.detectMarkers(
    image
)

print("IDs:", ids)

cv2.imshow("Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()