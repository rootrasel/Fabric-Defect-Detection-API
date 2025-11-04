from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from ultralytics import YOLO
from PIL import Image
import io
import uuid
import os

# Create app
app = FastAPI(title="Fabric Defect Detection API")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Load model
model = YOLO("./models/Finall_fabric_model.pt")

# Make sure static folder exists
os.makedirs("static", exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Confidence threshold
CONF_THRESH = 0.5  

@app.get("/")
def home():
    return {"message": "API is running."}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        image_bytes = await file.read()
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

        # Run inference
        results = model(image)
        boxes = results[0].boxes
        names = results[0].names

        prediction = "Non-defective"
        confidence = 0.0

        if len(boxes) > 0:
            # Filter high-confidence detections
            conf_values = boxes.conf.tolist()
            high_conf = [c for c in conf_values if c >= CONF_THRESH]

            if len(high_conf) > 0:
                prediction = "Defective"
                confidence = max(high_conf)

                output_path = f"static/detected_{uuid.uuid4().hex[:8]}.jpg"
                results[0].save(filename=output_path)
            else:
                output_path = f"static/non_defective_{uuid.uuid4().hex[:8]}.jpg"
                image.save(output_path)
        else:
            output_path = f"static/non_defective_{uuid.uuid4().hex[:8]}.jpg"
            image.save(output_path)

        return JSONResponse({
            "prediction": prediction,
            "confidence": confidence,
            "detected_image_url": f"/{output_path}"
        })

    except Exception as e:
        import traceback
import utils.transport
import utils.session
        traceback.print_exc()
        return JSONResponse(status_code=500, content={"error": str(e)})
