import os
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, HTTPException
import base64
from google.cloud import aiplatform
from google.cloud.aiplatform.gapic.schema import predict
from fastapi.middleware.cors import CORSMiddleware

# Load the variables from the .env file
load_dotenv()

app = FastAPI(title="Bath-O-Meter API")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://pddf0ljm-5173.inc1.devtunnels.ms",   # No trailing slash
    "https://pddf0ljm-5173.inc1.devtunnels.ms/",  # With trailing slash
    "https://learning-model-451609.web.app/",
    "https://learning-model-451609.web.app",

]

app.add_middleware(
    CORSMiddleware,
    allow_origins= origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Read from environment variables
PROJECT_ID = os.getenv("PROJECT_ID")
ENDPOINT_ID = os.getenv("ENDPOINT_ID")
LOCATION = os.getenv("LOCATION")

# Initialize Vertex AI client
client_options = {"api_endpoint": f"{LOCATION}-aiplatform.googleapis.com"}
client = aiplatform.gapic.PredictionServiceClient(client_options=client_options)
endpoint_path = f"projects/{PROJECT_ID}/locations/{LOCATION}/endpoints/{ENDPOINT_ID}"

@app.post("/check-hygiene")
async def check_hygiene(file: UploadFile = File(...)):
    try:
        # 1. Read the uploaded image
        content = await file.read()
        encoded_content = base64.b64encode(content).decode("utf-8")

        # 2. Prepare for Vertex AI
        instance = predict.instance.ImageClassificationPredictionInstance(
            content=encoded_content,
        ).to_value()
        
        parameters = predict.params.ImageClassificationPredictionParams(
            confidence_threshold=0.5,
        ).to_value()

        # 3. Get Prediction
        response = client.predict(
            endpoint=endpoint_path, 
            instances=[instance], 
            parameters=parameters
        )

        # 4. Process Verdict
        prediction = response.predictions[0]
        results = dict(zip(prediction['displayNames'], prediction['confidences']))
        
        # Get the highest confidence label
        top_label = max(results, key=results.get)
        confidence = results[top_label] * 100

        verdict = "You look fresh!" if top_label == "fresh_clean" else "Please take a bath."
        
        return {
            "status": "success",
            "label": top_label,
            "confidence": f"{confidence:.2f}%",
            "verdict": verdict
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def home():
    return {"message": "Bath-O-Meter API is Online"}