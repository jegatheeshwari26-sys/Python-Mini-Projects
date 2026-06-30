import cv2
import face_recognition
import os
import json
import numpy as np
from datetime import datetime

print("========== ML BASED FACE ACCESS SYSTEM ==========")

# Create folders
if not os.path.exists("Json"):
    os.makedirs("Json")

if not os.path.exists("saved_faces"):
    os.makedirs("saved_faces")

# JSON database file
face_json = "Json/face_database.json"

# Create empty JSON file if not exists
if not os.path.exists(face_json):
    with open(face_json, "w") as file:
        json.dump([], file, indent=4)

# Load face database
with open(face_json, "r") as file:
    face_logs = json.load(file)

# Store ML face embeddings
known_face_encodings = []
known_face_ids = []
known_face_status = []

last_saved_time = {}
unknown_face_timer = {}

SAVE_COOLDOWN = 30
BLOCK_SECONDS = 5
MATCH_THRESHOLD = 0.52

# Load stored embeddings
for data in face_logs:

    if "embeddings" in data:
        known_face_encodings.append(
            np.array(data["embeddings"][0])
        )

        known_face_ids.append(data["face_id"])

        known_face_status.append(data["status"])

    elif "embedding" in data:

        known_face_encodings.append(
            np.array(data["embedding"])
        )

        known_face_ids.append(data["face_id"])

        known_face_status.append(data["status"])

face_id_counter = len(face_logs) + 1

# Start webcam
camera = cv2.VideoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not camera.isOpened():
    print("[ERROR] Cannot open camera.")
    exit(1)

print("\n================================")
print("ML FACE RECOGNITION STARTED")
print("Press Q to Quit")
print("================================")


# Save detected face
def save_face(face_id,
              frame,
              top,
              right,
              bottom,
              left,
              status,
              current_date,
              current_time,
              face_encoding,
              now):

    face_image = frame[top:bottom, left:right]

    if face_image.size == 0:
        return

    embedded_face = cv2.resize(
        face_image,
        (200, 200)
    )

    timestamp = now.strftime("%Y-%m-%d_%H-%M-%S")

    image_name = f"{face_id}_{timestamp}.jpg"

    image_path = os.path.join(
        "saved_faces",
        image_name
    )

    cv2.imwrite(image_path, embedded_face)

    print(f"Face Saved: {image_name}")

    # Store face details
    face_data = {
        "face_id": face_id,
        "file_name": image_name,
        "status": status,
        "date": current_date,
        "time": current_time,
        "embedding": face_encoding.tolist()
    }

    face_logs.append(face_data)

    with open(face_json, "w") as file:
        json.dump(face_logs, file, indent=4)


# Draw Bigger Face Rectangle
def draw_face(frame,
              left,
              top,
              right,
              bottom,
              color,
              face_id,
              label):

    # Increase rectangle size
    padding = 35

    top = max(0, top - padding)
    right = min(frame.shape[1], right + padding)
    bottom = min(frame.shape[0], bottom + padding)
    left = max(0, left - padding)

    # Draw rectangle
    cv2.rectangle(
        frame,
        (left, top),
        (right, bottom),
        color,
        4
    )

    # Label background
    cv2.rectangle(
        frame,
        (left, top - 35),
        (right, top),
        color,
        -1
    )

    # Display label
    cv2.putText(
        frame,
        f"{face_id} - {label}",
        (left + 5, top - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )


frame_count = 0

while True:

    ret, frame = camera.read()

    if not ret or frame is None:
        print("Camera Error")
        break

    frame_count += 1

    now = datetime.now()

    current_date = now.strftime("%d-%m-%Y")
    current_time = now.strftime("%H:%M:%S")

    # Display date and time
    cv2.putText(
        frame,
        f"Date: {current_date}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Time: {current_time}",
        (10, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        "Press Q to Quit",
        (10, frame.shape[0] - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )

    # ML based face detection
    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    rgb_frame = np.array(
        rgb_frame,
        dtype=np.uint8
    )

    # Detect face locations
    face_locations = face_recognition.face_locations(
        rgb_frame,
        model="hog"
    )

    # Generate ML face embeddings
    face_encodings = face_recognition.face_encodings(
        rgb_frame,
        face_locations
    )

    for face_encoding, face_location in zip(
            face_encodings,
            face_locations):

        top, right, bottom, left = face_location

        face_id = ""
        status = "allow"
        matched = False

        # Compare with stored ML embeddings
        if len(known_face_encodings) > 0:

            matches = face_recognition.compare_faces(
                known_face_encodings,
                face_encoding,
                tolerance=MATCH_THRESHOLD
            )

            face_distances = face_recognition.face_distance(
                known_face_encodings,
                face_encoding
            )

            best_match_index = np.argmin(
                face_distances
            )

            if matches[best_match_index]:

                matched = True

                face_id = known_face_ids[
                    best_match_index
                ]

                status = known_face_status[
                    best_match_index
                ]

        # Unknown face handling
        if not matched:

            existing_key = None

            for key, val in unknown_face_timer.items():

                if isinstance(val, dict) and "embedding" in val:

                    d = float(
                        face_recognition.face_distance(
                            [val["embedding"]],
                            face_encoding
                        )[0]
                    )

                    if d <= MATCH_THRESHOLD:
                        existing_key = key
                        break

            if existing_key is None:

                temp_key = f"FACE_{face_id_counter}"

                face_id_counter += 1

                unknown_face_timer[temp_key] = {
                    "first_seen": now,
                    "embedding": face_encoding
                }

                existing_key = temp_key

            elapsed = (
                now -
                unknown_face_timer[existing_key]["first_seen"]
            ).seconds

            if elapsed >= BLOCK_SECONDS:

                face_id = existing_key
                status = "block"

            else:

                face_id = (
                    f"UNKNOWN ({BLOCK_SECONDS - elapsed}s)"
                )

                status = "allow"

        save_new_face = False

        if face_id not in known_face_ids:

            save_new_face = True

        elif face_id in last_saved_time:

            if (
                now -
                last_saved_time[face_id]
            ).seconds > SAVE_COOLDOWN:

                save_new_face = True

        # Save face details
        if save_new_face and "UNKNOWN" not in face_id:

            save_face(
                face_id,
                frame,
                top,
                right,
                bottom,
                left,
                status,
                current_date,
                current_time,
                face_encoding,
                now
            )

            if face_id not in known_face_ids:

                known_face_encodings.append(
                    face_encoding
                )

                known_face_ids.append(
                    face_id
                )

                known_face_status.append(
                    status
                )

                if face_id in unknown_face_timer:
                    del unknown_face_timer[face_id]

            last_saved_time[face_id] = now

        # Display access result
        if status == "allow":

            color = (0, 255, 0)
            label = "ALLOW"

        else:

            color = (0, 0, 255)
            label = "BLOCK"

        draw_face(
            frame,
            left,
            top,
            right,
            bottom,
            color,
            face_id,
            label
        )

    # Display statistics
    cv2.putText(
        frame,
        f"Known: {len(known_face_ids)}  Tracking: {len(unknown_face_timer)}",
        (10, 90),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (200, 200, 200),
        1
    )

    cv2.imshow(
        "ML BASED FACE ACCESS SYSTEM",
        frame
    )

    # Press Q to quit
    key = cv2.waitKey(1)

    if key != -1:

        key = key & 0xFF

        if (
            key == ord('q') or
            key == ord('Q') or
            key == 27
        ):

            print("Quitting...")
            break

camera.release()

cv2.destroyAllWindows()

print("Program Closed")