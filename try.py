import cv2
import serial
from yolov5.detect import detect  # Replace with your YOLOv5 detection function

# Connect to Arduino
arduino = serial.Serial('COM8', 9600)  # Adjust the port and baud rate according to your Arduino setup

# Function to detect humans using YOLOv5
def detect_humans(image):
    # Call your YOLOv5 detection function here
    # Replace this with your actual detection code
    detections = detect(image)
    
    # Check if human detected
    for label, bbox in detections:
        if label == 'human':
            return True
    return False

# Main loop
while True:
    # Capture frame from camera or video stream
    ret, frame = cv2.VideoCapture(0).read()  # Adjust camera index if needed

    # Detect humans
    if detect_humans(frame):
        # Send signal to Arduino
        arduino.write(b'1')  # Send integer 1 as bytes
