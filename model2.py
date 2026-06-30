import os
import json
from datetime import datetime

print("========== BACKEND DEVELOPER MODULE ==========")

# Create folders
if not os.path.exists("Json"):
    os.makedirs("Json")

if not os.path.exists("saved_faces"):
    os.makedirs("saved_faces")

face_json = "Json/face_database.json"

# Create JSON database
if not os.path.exists(face_json):

    with open(face_json, "w") as file:
        json.dump([], file, indent=4)

# Save Face Data
def save_face_data(face_id,
                   file_name,
                   status):

    with open(face_json, "r") as file:
        data = json.load(file)

    now = datetime.now()

    face_record = {

        "face_id": face_id,

        "file_name": file_name,

        "status": status,

        "date": now.strftime("%d-%m-%Y"),

        "time": now.strftime("%H:%M:%S")
    }

    data.append(face_record)

    with open(face_json, "w") as file:
        json.dump(data, file, indent=4)

    print("Face Data Saved Successfully")

# Example Data
save_face_data(
    "FACE_1",
    "FACE_1.jpg",
    "ALLOW"
)