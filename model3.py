import face_recognition
import numpy as np

print("========== ML RESEARCHER MODULE ==========")

# Example ML embeddings
embedding1 = np.random.rand(128)
embedding2 = np.random.rand(128)

# Calculate similarity distance
distance = face_recognition.face_distance(
    [embedding1],
    embedding2
)

print("Face Distance:", distance)

# ML Threshold
MATCH_THRESHOLD = 0.52

# Accuracy Check
if distance[0] <= MATCH_THRESHOLD:

    print("MATCHED FACE")

else:

    print("NOT MATCHED")

# Threshold Experiment
print("\nThreshold Analysis")

for threshold in [0.40, 0.52, 0.60]:

    if distance[0] <= threshold:

        print(
            f"Threshold {threshold} : MATCH"
        )

    else:

        print(
            f"Threshold {threshold} : NO MATCH"
        )