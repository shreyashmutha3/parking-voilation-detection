import cv2
from ultralytics import YOLO
import serial
import time
import pyautogui
# Load YOLOv8 model
model = YOLO('yolov8n.pt')  # Ensure you have the YOLOv8 weights

# Define target classes
target_classes = ["car"]
ARDUINO_PORT = 'COM17'  
ARDUINO_BAUDRATE = 9600  
arduino = serial.Serial(port=ARDUINO_PORT, baudrate=ARDUINO_BAUDRATE, timeout=0.1)

# Open the webcam
cap = cv2.VideoCapture(0)
counter =0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    results = model(frame)

    # Process detections
    for result in results:
        for box in result.boxes:
            class_name = model.names[int(box.cls)]
            if class_name in target_classes:
                x1, y1, x2, y2 = map(int, box.xyxy[0]) 
                confidence = box.conf[0] 

                # Draw bounding box and label
                color = (0, 255, 0)
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                label = f"{class_name} {confidence:.2f}"
                cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
                arduino.write(b'g')
                time.sleep(1)
                



    cv2.imshow('Parking violation Detection', frame)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
