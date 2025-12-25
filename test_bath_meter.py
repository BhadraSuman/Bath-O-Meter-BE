import base64
from google.cloud import aiplatform
from google.cloud.aiplatform.gapic.schema import predict

def predict_bath_status(project_id, endpoint_id, file_path, location="us-central1"):
    # 1. Initialize the client
    client_options = {"api_endpoint": f"{location}-aiplatform.googleapis.com"}
    client = aiplatform.gapic.PredictionServiceClient(client_options=client_options)

    # 2. Prepare the image
    with open(file_path, "rb") as f:
        file_content = f.read()
    
    # Vertex AI expects images to be base64 encoded
    encoded_content = base64.b64encode(file_content).decode("utf-8")
    
    instance = predict.instance.ImageClassificationPredictionInstance(
        content=encoded_content,
    ).to_value()
    
    instances = [instance]
    parameters = predict.params.ImageClassificationPredictionParams(
        confidence_threshold=0.5,
        max_predictions=5,
    ).to_value()

    # 3. Call the Endpoint
    endpoint = f"projects/{project_id}/locations/{location}/endpoints/{endpoint_id}"
    response = client.predict(
        endpoint=endpoint, instances=instances, parameters=parameters
    )

    # 4. Parse the results
    print(f"\n--- Bath-O-Meter Results for {file_path} ---")
    predictions = response.predictions
    for prediction in predictions:
        # Vertex AI returns lists of labels and their confidence scores
        confidences = prediction['confidences']
        display_names = prediction['displayNames']
        
        for i in range(len(display_names)):
            label = display_names[i]
            score = confidences[i] * 100
            print(f"Result: {label} | Confidence: {score:.2f}%")
            
            # Add some personality to the output
            if label == "fresh_clean" and score > 80:
                print("Verdict: You look like you just stepped out of a waterfall! ✨")
            elif label == "needs_bath" and score > 70:
                print("Verdict: The AI detects 'The Funk'. Please find a shower. 🧼")

# --- SETTINGS ---
# You will get these from the Vertex AI Console after training
PROJECT_ID = "learning-model-451609"
ENDPOINT_ID = "1824115079247822848"
LOCATION = "us-central1" # Or wherever you deployed
IMAGE_PATH = "need_bath_test.jpg" # A photo you want to test

predict_bath_status(PROJECT_ID, ENDPOINT_ID, IMAGE_PATH, LOCATION)