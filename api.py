from flask import Flask, jsonify
from picamera2 import Picamera2
from ultralytics import YOLO
from collections import Counter
from threading import Lock
import time

app = Flask(__name__)
model = YOLO("yolo11n.pt")
camera_lock = Lock()

food_names = {
    "apple": "蘋果",
    "banana": "香蕉",
    "orange": "橘子",
    "broccoli": "花椰菜",
    "carrot": "紅蘿蔔"
}

@app.route("/")
def home():
    return "FreshGuard API is running"

@app.route("/detect", methods=["POST"])
def detect():
    with camera_lock:
        try:
            camera = Picamera2()
            try:
                camera.configure(
                    camera.create_still_configuration()
                )
                camera.start()
                time.sleep(2)
                camera.capture_file("food.jpg")
            finally:
                camera.close()

            results = model(
                "food.jpg",
                device="cpu",
                conf=0.5
            )

            counts = Counter()

            for result in results:
                for box in result.boxes:
                    name = model.names[int(box.cls.item())]
                    if name in food_names:
                        counts[food_names[name]] += 1

            foods = [
                {"name": name, "quantity": quantity}
                for name, quantity in counts.items()
            ]

            return jsonify({
                "success": True,
                "foods": foods
            })

        except Exception as e:
            return jsonify({
                "success": False,
                "error": str(e)
            }), 500

app.run(host="0.0.0.0", port=5000)
