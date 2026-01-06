import face_recognition
import pickle

def get_face_encoding(image_path):
    image = face_recognition.load_image_file(image_path)
    encodings = face_recognition.face_encodings(image)

    if len(encodings) != 1:
        return None  # no face or multiple faces

    return pickle.dumps(encodings[0])
