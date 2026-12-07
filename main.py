import cv2

video = cv2.VideoCapture(0)

def get_frame():
    success, frame = video.read()
    encoded_success, encoded_image = cv2.imencode(".jpg", frame)
    frame = encoded_image.tobytes()
    yield(b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
