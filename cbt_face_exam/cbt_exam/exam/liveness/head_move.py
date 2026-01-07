import face_recognition
import numpy as np

"""
Head movement detection using nose position shift.
We track nose X-coordinate movement across frames.
"""


def detect_head_movement(rgb_frame, state):
    """
    state = {
        "center_x": None,
        "moved_left": False,
        "moved_right": False
    }
    """

    landmarks_list = face_recognition.face_landmarks(rgb_frame)

    if not landmarks_list:
        return False, state

    landmarks = landmarks_list[0]

    # Nose tip is approx the 3rd point
    nose = landmarks['nose_tip'][2]
    nose_x = nose[0]

    if state["center_x"] is None:
        state["center_x"] = nose_x
        return False, state

    delta = nose_x - state["center_x"]

    THRESHOLD = 15  # pixels

    if delta < -THRESHOLD:
        state["moved_left"] = True

    if delta > THRESHOLD:
        state["moved_right"] = True

    if state["moved_left"] and state["moved_right"]:
        return True, state

    return False, state
