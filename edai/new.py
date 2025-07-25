import cv2
from ultralytics import YOLO
import serial
import time
import pyautogui
import os  # For folder creation

# Load YOLOv8 model
model = YOLO('yolov8n.pt')  # Ensure you have the YOLOv8 weights

# Define target classes
target_classes = ["car"]
ARDUINO_PORT = 'COM17'  
ARDUINO_BAUDRATE = 9600  
arduino = serial.Serial(port=ARDUINO_PORT, baudrate=ARDUINO_BAUDRATE, timeout=0.1)

# Define the video path and screenshot directory
video_path = "C:/Documents/WhatsApp Video 2024-11-22 at 15.23.03_31f7aa0f.mp4"
screenshot_folder = "C:/Documents/yolov5/screenshot"

# Create the screenshot directory if it doesn't exist
os.makedirs(screenshot_folder, exist_ok=True)

# Open the pre-recorded video
cap = cv2.VideoCapture(video_path)

start_time = time.time()  # Record the start time

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("End of video.")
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
                
                # Check if one minute has passed
                elapsed_time = time.time() - start_time
                if elapsed_time >= 60:
                    # Save screenshot to the specified folder
                    screenshot_filename = os.path.join(
                        screenshot_folder, f"screenshot_{int(time.time())}.png"
                    )
                    cv2.imwrite(screenshot_filename, frame)
                    print(f"Screenshot saved as {screenshot_filename}")
                    start_time = time.time()  # Reset the timer

    # Show the video frame
    cv2.imshow('Parking Violation Detection', frame)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
