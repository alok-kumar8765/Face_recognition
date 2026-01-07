import face_recognition
import numpy as np

# Tuned for laptop webcams
EYE_AR_THRESH = 0.25
EYE_AR_CONSEC_FRAMES = 2


def eye_aspect_ratio(eye):
    A = np.linalg.norm(eye[1] - eye[5])
    B = np.linalg.norm(eye[2] - eye[4])
    C = np.linalg.norm(eye[0] - eye[3])
    return (A + B) / (2.0 * C)


def detect_blink(rgb_frame, state):

    counter = state.get('counter', 0)
    blinks = state.get('blinks', 0)

    landmarks = face_recognition.face_landmarks(rgb_frame)

    if not landmarks:
        return False, state   # no face found

    lm = landmarks[0]

    if 'left_eye' not in lm or 'right_eye' not in lm:
        return False, state

    leftEAR = eye_aspect_ratio(np.array(lm['left_eye']))
    rightEAR = eye_aspect_ratio(np.array(lm['right_eye']))

    ear = (leftEAR + rightEAR) / 2.0

    # 👁 eye closed
    if ear < EYE_AR_THRESH:
        counter += 1
    else:
        if counter >= EYE_AR_CONSEC_FRAMES:
            blinks += 1
            counter = 0
            return True, {'counter': counter, 'blinks': blinks}

        counter = 0

    return False, {'counter': counter, 'blinks': blinks}
