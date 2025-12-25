import os

# Update this with YOUR bucket name from Step 1
BUCKET_NAME = "bath-meter-data-suman" 

output_file = "vertex_import.csv"
categories = ["fresh_clean", "needs_bath"]

with open(output_file, "w") as f:
    for category in categories:
        # Loop through your local folders to get the filenames
        local_path = f"dataset/{category}"
        for filename in os.listdir(local_path):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                # Create the Cloud Storage path
                gcs_path = f"gs://{BUCKET_NAME}/{category}/{filename}"
                f.write(f"{gcs_path},{category}\n")

print(f"✅ Created {output_file}. Now upload this CSV to your GCS bucket too!")