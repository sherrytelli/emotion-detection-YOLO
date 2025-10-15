from ultralytics import YOLO
import cv2

model = YOLO("C:\\UNI\\programming practice\\python\\emotion detection\\best.pt")

webcam = cv2.VideoCapture(0)

webcam.set(cv2.CAP_PROP_FRAME_WIDTH, 196)
webcam.set(cv2.CAP_PROP_FRAME_HEIGHT, 196)

if not webcam.isOpened():
    raise IOError("webcam not open")

while True:
    ret, frame = webcam.read()
    
    if not ret:
        break
    
    results = model(frame)
    annotated_frame = results[0].plot()
    
    cv2.imshow("YOLO webcam", annotated_frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
webcam.release()
cv2.destroyAllWindows()