import cv2
import time

# Camera initialize करने का better तरीका
def setup_camera():
    # Method 1: DirectShow use करें
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    
    # Camera settings
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
    # Camera को initialize होने का time दें
    time.sleep(2)
    
    return cap

# Usage
print("🚀 Starting Enhanced People Counter...")
camera = setup_camera()

# Check if camera works
if camera.isOpened():
    ret, frame = camera.read()
    if ret:
        print("✅ Camera working perfectly!")
    else:
        print("❌ Camera connected but no frame received")
else:
    print("❌ Camera not accessible")