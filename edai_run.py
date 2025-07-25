import cv2
from ultralytics import YOLO
import serial
import time
import pyautogui
import os  # For folder creation


model = YOLO('yolov8n.pt')  # Ensure you have the YOLOv8 weights

# Define target classes
target_classes = ["car"]
ARDUINO_PORT = 'COM17'  
ARDUINO_BAUDRATE = 9600  
arduino = serial.Serial(port=ARDUINO_PORT, baudrate=ARDUINO_BAUDRATE, timeout=0.1)

# Define the screenshot directory
screenshot_folder = "C:/Documents/yolov5/screenshot"
os.makedirs(screenshot_folder, exist_ok=True)  # Create folder if not exists

# Ask the user for input source
print("Choose input source:")
print("1. Webcam")
print("2. Pre-recorded video")
choice = input("Enter your choice (1 or 2): ")

if choice == "1":
    cap = cv2.VideoCapture(0)  # Use webcam
elif choice == "2":
    video_path = input("Enter the path to the video file: ")
    cap = cv2.VideoCapture(video_path)  # Use pre-recorded video
else:
    print("Invalid choice. Exiting.")
    exit()

start_time = time.time()  # Record the start time

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("End of video or unable to capture frame.")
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
                color = (247, 7, 7)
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
