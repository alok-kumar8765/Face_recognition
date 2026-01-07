import numpy as np
from scipy.spatial import distance as dist
import face_recognition


def eye_aspect_ratio(eye):
    # compute euclidean distances
    A = dist.euclidean(eye[1], eye[5])
    B = dist.euclidean(eye[2], eye[4])
    C = dist.euclidean(eye[0], eye[3])

    ear = (A + B) / (2.0 * C)
    return ear


def detect_blink(rgb_frame, blink_state):
    """
    blink_state = dict passed between frames
    """
    landmarks_list = face_recognition.face_landmarks(rgb_frame)

    if not landmarks_list:
        return False, blink_state

    landmarks = landmarks_list[0]

    left_eye = landmarks['left_eye']
    right_eye = landmarks['right_eye']

    left_ear = eye_aspect_ratio(left_eye)
    right_ear = eye_aspect_ratio(right_eye)

    ear = (left_ear + right_ear) / 2.0

    EAR_THRESHOLD = 0.22
    EAR_CONSEC_FRAMES = 2

    if ear < EAR_THRESHOLD:
        blink_state["counter"] += 1
    else:
        if blink_state["counter"] >= EAR_CONSEC_FRAMES:
            blink_state["blinks"] += 1
        blink_state["counter"] = 0

    return blink_state["blinks"] >= 1, blink_state
