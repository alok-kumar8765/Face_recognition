from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from exam.forms import BugReportForm
from django.contrib import messages

import base64
import json
import pickle
import numpy as np
import cv2
import face_recognition
from candidates.models import Candidate


# ----------------------------
# GET PAGE: Webcam UI
# ----------------------------
def exam_login(request):
    """
    Renders the exam face verification page (GET request)
    """
    return render(request, 'exam/verify.html')


# ----------------------------
# POST API: Face Verification
# ----------------------------
@csrf_exempt
def verify_face(request):
    """
    Receives webcam image and verifies face (POST request)
    """
    if request.method != 'POST':
        return JsonResponse({'message': 'Invalid request'}, status=400)

    try:
        data = json.loads(request.body)
        reg_id = data.get('reg_id')
        image_data = data.get('image')   
        

    except Exception:
        return JsonResponse({'message': 'Invalid data format'}, status=400)

    if not reg_id or not image_data:
        return JsonResponse({'message': 'Missing registration ID or image'}, status=400)

    try:
        candidate = Candidate.objects.get(registration_id=reg_id)
    except Candidate.DoesNotExist:
        return JsonResponse({'message': 'Invalid Registration ID'}, status=404)

    # Decode base64 image
    try:
        header, encoded = image_data.split(',', 1)
        image_bytes = base64.b64decode(encoded)
        np_arr = np.frombuffer(image_bytes, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    except Exception:
        return JsonResponse({'message': 'Image decode failed'}, status=400)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    encodings = face_recognition.face_encodings(rgb_frame)

    if len(encodings) != 1:
        return JsonResponse({'message': 'Face not clear or multiple faces detected'})

    live_encoding = encodings[0]
    stored_encoding = pickle.loads(candidate.face_encoding)

    distance = face_recognition.face_distance(
        [stored_encoding], live_encoding
    )[0]

    if distance <= 0.6:
        return JsonResponse({
            'message': '✅ Face Verified. Exam Allowed',
            'distance': round(float(distance), 4)
        })
    else:
        return JsonResponse({
            'message': '❌ Face Mismatch. Access Denied',
            'distance': round(float(distance), 4)
        })

def report_bug(request):
    if request.method == 'POST':
        form = BugReportForm(request.POST, request.FILES)
        if form.is_valid():
            bug = form.save(commit=False)
            bug.user = request.user
            bug.save()
            messages.success(request, "Bug reported successfully!")
            return redirect('report_bug')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = BugReportForm()
    return render(request, 'exam/report_bug.html', {'form': form})