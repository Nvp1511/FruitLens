import base64
import io
import json
import os
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import numpy as np
from flask import Flask, request
from PIL import Image, ImageOps
from tensorflow import keras

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 11 * 1024 * 1024
folder = Path(__file__).resolve().parent / "model"
labels = json.loads((folder / "classes.json").read_text(encoding="utf-8"))
names = ["Cam · Đốm đen", "Cam · Loét", "Cam · Tươi", "Cam · Vàng lá gân xanh",
         "Lựu · Đốm Alternaria", "Lựu · Thán thư", "Lựu · Cháy lá do vi khuẩn",
         "Lựu · Đốm Cercospora", "Lựu · Khỏe mạnh"]
model = keras.models.load_model(folder / "best_model.keras", compile=False)
assert model.input_shape[1:] == (224, 224, 3) and model.output_shape[-1] == len(labels) == len(names)
network = keras.Model(model.inputs[0], [model.output, model.get_layer("gap").input])
weights = model.get_layer("predictions").get_weights()[0]


def overlay(img, features, index):
    # Class activation map for GAP -> dropout (off) -> dense.
    values = np.maximum(features @ weights[:, index], 0)
    if values.max() <= 0:
        return None
    mask = Image.fromarray(np.uint8(values / values.max() * 255)).resize(img.size, Image.Resampling.BILINEAR)
    colors = ImageOps.colorize(mask, "#182965", "#ff3720", mid="#ffdf59")
    buf = io.BytesIO()
    Image.blend(img, colors, 0.47).save(buf, "PNG")
    return base64.b64encode(buf.getvalue()).decode()


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.errorhandler(413)
def large(_):
    return {"error": "Ảnh vượt quá 10 MB."}, 413


@app.post("/predict")
def predict():
    file = request.files.get("image")
    if file is None:
        return {"error": "Hãy chọn một ảnh."}, 400
    data = file.read()
    if len(data) > 10 * 1024**2:
        return large(None)
    try:
        with Image.open(io.BytesIO(data), formats=["JPEG", "PNG", "WEBP"]) as src:
            if src.width * src.height > 25000000:
                return {"error": "Hãy chọn ảnh dưới 25 megapixel."}, 400
            img = ImageOps.exif_transpose(src).convert("RGB").resize((224, 224), Image.Resampling.BILINEAR)
    except (OSError, ValueError, Image.DecompressionBombError, SyntaxError):
        return {"error": "Không đọc được ảnh. Hãy chọn JPG, PNG hoặc WebP."}, 400
    # The model already includes Rescaling(1/127.5, offset=-1).
    scores, features = network(np.asarray(img, dtype=np.float32)[None], training=False)
    scores = scores.numpy()[0]
    order = np.argsort(-scores)
    return {"results": [dict(name=names[i], label=labels[i], score=float(scores[i])) for i in order],
            "cam": overlay(img, features.numpy()[0], order[0])}


if __name__ == "__main__":
    print("Mở http://127.0.0.1:5050 để dùng FruitLens")
    app.run(host="127.0.0.1", port=5050, debug=False)

# Vercel tìm biến ASGI/WSGI ứng dụng qua module Python.
application = app
