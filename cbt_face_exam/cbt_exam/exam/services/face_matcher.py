import face_recognition
import numpy as np

# Relaxed threshold for CBT environments
FACE_MATCH_THRESHOLD = 0.65


def match_face(rgb_frame, stored_encoding):

    encodings = face_recognition.face_encodings(rgb_frame)

    # ❌ No face or multiple faces
    if len(encodings) != 1:
        return False, None

    live_encoding = encodings[0]

    distance = face_recognition.face_distance(
        [stored_encoding], live_encoding
    )[0]

    success = distance <= FACE_MATCH_THRESHOLD

    return success, distance
