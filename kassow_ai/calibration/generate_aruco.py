import cv2

# Create dictionary
aruco_dict = cv2.aruco.getPredefinedDictionary(
    cv2.aruco.DICT_4X4_50
)

# Generate marker ID 0
marker = cv2.aruco.generateImageMarker(
    aruco_dict,
    0,
    600
)

cv2.imwrite(
    "aruco_marker_0.png",
    marker
)

print("Marker saved as aruco_marker_0.png")