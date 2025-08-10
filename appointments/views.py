from django.shortcuts import render, redirect
from .models import Doctor, Appointment, Patient
from .forms import AppointmentForm, PrescriptionForm, TestResultUploadForm
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings

@login_required
def dashboard(request):
    # Show appointments and doctor availability
    user = request.user
    if hasattr(user, 'doctor'):
        appointments = Appointment.objects.filter(doctor=user.doctor)
    elif hasattr(user, 'patient'):
        appointments = Appointment.objects.filter(patient=user.patient)
    else:
        appointments = Appointment.objects.none()

    return render(request, 'appointments/dashboard.html', {'appointments': appointments})

@login_required
def schedule_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appt = form.save(commit=False)
            appt.patient = request.user.patient
            appt.save()
            # Send reminder email or SMS here (simplified)
            send_mail(
                'Appointment Scheduled',
                f'Your appointment is scheduled for {appt.date} at {appt.time_slot}',
                settings.DEFAULT_FROM_EMAIL,
                [request.user.email],
            )
            return redirect('dashboard')
    else:
        form = AppointmentForm()
    return render(request, 'appointments/schedule.html', {'form': form})

@login_required
def upload_test_result(request):
    if request.method == 'POST':
        form = TestResultUploadForm(request.POST, request.FILES)
        if form.is_valid():
            f = form.cleaned_data['test_result_file']
            # Save file securely; simplified example:
            with open(f'media/test_results/{f.name}', 'wb+') as destination:
                for chunk in f.chunks():
                    destination.write(chunk)
            return redirect('dashboard')
    else:
        form = TestResultUploadForm()
    return render(request, 'appointments/upload.html', {'form': form})
