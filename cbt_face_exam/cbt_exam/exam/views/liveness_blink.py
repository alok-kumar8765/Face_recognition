from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json, cv2
from django.shortcuts import render

from exam.services.image_decoder import decode_base64_image
from exam.liveness.blink import detect_blink


@csrf_exempt
def blink_only_verify(request):
    # ----------------------------
    # GET: Open webcam UI
    # ----------------------------
    if request.method == 'GET':
        return render(request, 'exam/liveness_only.html')

    # ----------------------------
    # POST: Verify face
    # ----------------------------
    
    # ✅ MUST CHECK METHOD
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)

    # ✅ MUST CHECK EMPTY BODY
    if not request.body:
        return JsonResponse({'error': 'Empty request body'}, status=400)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError as e:
        return JsonResponse({'error': f'Invalid JSON: {str(e)}'}, status=400)

    if 'image' not in data:
        return JsonResponse({'error': 'Image missing'}, status=400)

    frame = decode_base64_image(data['image'])
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    detected, state = detect_blink(
        rgb,
        data.get('state', {'counter': 0, 'blinks': 0})
    )

    return JsonResponse({
        'blink_detected': detected,
        'state': state
    })
