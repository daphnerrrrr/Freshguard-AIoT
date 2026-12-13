

from picamera2 import Picamera2
from ultralytics import YOLO
from collections import Counter
import time

# 拍照
camera = Picamera2()
camera.configure(camera.create_still_configuration())
camera.start()
time.sleep(3)
camera.capture_file("food.jpg")
camera.stop()
camera.close()

# 載入 AI 模型
model = YOLO("yolo11n.pt")

# 辨識照片
results = model("food.jpg", device="cpu", conf=0.5)

# 支援的食材
food_names = {
    "apple": "蘋果",
    "banana": "香蕉",
    "orange": "柳橙",
    "broccoli": "花椰菜",
    "carrot": "紅蘿蔔"
}

# 統計食材數量
counts = Counter()

for result in results:
    for box in result.boxes:
        name = model.names[int(box.cls.item())]

        if name in food_names:
            counts[food_names[name]] += 1

# 顯示結果
print("\n===== FreshGuard 食材辨識結果 =====")

if counts:
    for name, quantity in counts.items():
        print(f"{name}：{quantity} 個")
else:
    print("未辨識到支援的食材")

results[0].save(filename="food_result.jpg")
