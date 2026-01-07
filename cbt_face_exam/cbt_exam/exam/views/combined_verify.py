from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json, pickle, cv2

from candidates.models import Candidate
from exam.services.image_decoder import decode_base64_image
from exam.services.face_matcher import match_face
from exam.liveness.blink import detect_blink
from exam.liveness.head_move import detect_head_movement


@csrf_exempt
def face_with_liveness(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST request required'}, status=400)

    try:
        data = json.loads(request.body)
        reg_id = data.get('reg_id')
        image_data = data.get('image')
    except Exception:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    if not reg_id or not image_data:
        return JsonResponse({'error': 'Missing reg_id or image'}, status=400)

    try:
        candidate = Candidate.objects.get(registration_id=reg_id)
    except Candidate.DoesNotExist:
        return JsonResponse({'error': 'Invalid registration ID'}, status=404)

    frame = decode_base64_image(image_data)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # ----------------------------
    # LIVENESS STATE (SEPARATE)
    # ----------------------------
    state = data.get('state', {
        'blink': {'counter': 0, 'blinks': 0},
        'head': {
            'center_x': None,
            'moved_left': False,
            'moved_right': False
        }
    })

    # ----------------------------
    # BLINK DETECTION
    # ----------------------------
    blink_ok, blink_state = detect_blink(rgb, state['blink'])
    state['blink'] = blink_state

    if not blink_ok:
        return JsonResponse({
            'message': 'Please blink your eyes',
            'liveness': False,
            'state': state
        })

    # ----------------------------
    # HEAD MOVEMENT DETECTION
    # ----------------------------
    head_ok, head_state = detect_head_movement(rgb, state['head'])
    state['head'] = head_state

    if not head_ok:
        return JsonResponse({
            'message': 'Please turn your head left and right',
            'liveness': False,
            'state': state
        })

    # ----------------------------
    # FACE MATCHING (ONLY AFTER LIVENESS)
    # ----------------------------
    success, dist = match_face(
        rgb, pickle.loads(candidate.face_encoding)
    )

    return JsonResponse({
        'message': '✅ Liveness + Face Verified',
        'liveness': True,
        'face_match': success,
        'distance': round(float(dist), 4),
        'state': state
    })
