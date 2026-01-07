from django.shortcuts import render, redirect
from .forms import CandidateRegistrationForm
from .face_utils import get_face_encoding
from django.http import HttpResponse

def register_candidate(request):
    if request.method == 'POST':
        form = CandidateRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            candidate = form.save(commit=False)

            candidate.save()  # save photo first

            encoding = get_face_encoding(candidate.photo.path)

            if encoding is None:
                candidate.delete()
                return render(request, 'candidates/register.html', {
                    'form': form,
                    'error': 'Exactly ONE clear face must be visible'
                })

            candidate.face_encoding = encoding
            candidate.save()

            return redirect('register_success')

    else:
        form = CandidateRegistrationForm()

    return render(request, 'candidates/register.html', {'form': form})

def register_success(request):
    return render(request, 'candidates/register_success.html')
