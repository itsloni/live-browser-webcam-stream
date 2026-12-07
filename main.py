import cv2
import logging
from flask import Flask, render_template, Response

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

video = cv2.VideoCapture(0)

def get_frame():
    while True:
        success, frame = video.read()
        if not success:
            logging.warning("Failed to read frame from webcam. Stopping stream.")
            break
        encoded_success, encoded_image = cv2.imencode(".jpg", frame)
        if not encoded_success:
            continue
        frame = encoded_image.tobytes()
        yield(b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route("/video_feed_url")
def video_feed():
    return Response(get_frame(), mimetype='multipart/x-mixed-replace; boundary=frame')




if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)



