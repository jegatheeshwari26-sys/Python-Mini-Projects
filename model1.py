import cv2
import face_recognition
import numpy as np

print("========== ML DEVELOPER MODULE ==========")

camera = cv2.VideoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

known_face_encodings = []

MATCH_THRESHOLD = 0.52

# Draw Bigger Rectangle
def draw_face(frame, left, top, right, bottom, color, label):

    padding = 35

    top = max(0, top - padding)
    right = min(frame.shape[1], right + padding)
    bottom = min(frame.shape[0], bottom + padding)
    left = max(0, left - padding)

    cv2.rectangle(
        frame,
        (left, top),
        (right, bottom),
        color,
        4
    )

    cv2.putText(
        frame,
        label,
        (left, top - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        color,
        2
    )

while True:

    ret, frame = camera.read()

    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    # ML Face Detection
    face_locations = face_recognition.face_locations(
        rgb_frame,
        model="hog"
    )

    # ML Face Embeddings
    face_encodings = face_recognition.face_encodings(
        rgb_frame,
        face_locations
    )

    for face_encoding, face_location in zip(
            face_encodings,
            face_locations):

        top, right, bottom, left = face_location

        matched = False

        if len(known_face_encodings) > 0:

            matches = face_recognition.compare_faces(
                known_face_encodings,
                face_encoding,
                tolerance=MATCH_THRESHOLD
            )

            if True in matches:
                matched = True

        if matched:

            color = (0, 255, 0)
            label = "MATCHED"

        else:

            color = (0, 0, 255)
            label = "NEW FACE"

            known_face_encodings.append(
                face_encoding
            )

        draw_face(
            frame,
            left,
            top,
            right,
            bottom,
            color,
            label
        )

    cv2.imshow(
        "ML Developer Module",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()