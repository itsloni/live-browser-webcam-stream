# Live Browser Webcam Stream

A lightweight Python web application built with **Flask** and **OpenCV** that captures live webcam feeds and streams real-time MJPEG video directly to any browser on your local network.

## Key Features
* **Real-Time MJPEG Video Streaming:** Continuously reads frames from the system webcam (`cv2.VideoCapture`), encodes them to JPEG byte streams, and serves them over HTTP via `multipart/x-mixed-replace`.
* **Cross-Device Local Network Access:** Configured on `0.0.0.0:5001` with `debug=False` so phones, tablets, or other computers on the same Wi-Fi network can view the live feed safely.
* **Resilient Frame Handling:** Includes stream-read validation (`if not success`) and frame-encoding checks to prevent crashes if the camera disconnects or drops a frame.

## Project Structure
```text
live-browser-webcam-stream/
├── main.py             # Flask server and OpenCV MJPEG frame generator
├── templates/
│   └── index.html      # Frontend HTML page rendering the video stream
├── requirements.txt    # Python dependencies (flask, opencv-python)
├── .gitignore          # Ignored cache, editor, and virtual environment files
└── README.md           # Project documentation
```

## Setup & Usage

1. **Clone the repository and install dependencies:**
   ```bash
   git clone https://github.com/itsloni/live-browser-webcam-stream.git
   cd live-browser-webcam-stream
   pip install -r requirements.txt
   ```

2. **Start the streaming server:**
   ```bash
   python main.py
   ```

3. **View the live stream:**
   * **On the same machine:** Open `http://127.0.0.1:5001` in your browser.
   * **On another device (same Wi-Fi):** Find your machine's local IP address (`hostname -I` on Linux or `ipconfig` on Windows) and open `http://<your-local-ip>:5001`.
