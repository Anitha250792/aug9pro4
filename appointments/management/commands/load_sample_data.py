# appointments/management/commands/load_sample_data.py

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from appointments.models import Specialty, Doctor, Patient, Appointment, Prescription
from datetime import date, time

class Command(BaseCommand):
    help = "Load sample data for hospital appointment system"

    def handle(self, *args, **kwargs):
        # Clear existing data (optional)
        Appointment.objects.all().delete()
        Prescription.objects.all().delete()
        Doctor.objects.all().delete()
        Patient.objects.all().delete()
        Specialty.objects.all().delete()
        User.objects.filter(username__startswith='sample').delete()

        # Create specialties
        cardiology = Specialty.objects.create(name="Cardiology")
        pediatrics = Specialty.objects.create(name="Pediatrics")
        dermatology = Specialty.objects.create(name="Dermatology")

        # Create users and doctors
        u1 = User.objects.create_user(username='sampledoctor1', password='pass1234', first_name='Sarah', last_name='Johnson', email='sarah.johnson@example.com')
        doctor1 = Doctor.objects.create(user=u1, specialty=cardiology, available_days="Mon, Wed, Fri", available_hours="9am-3pm")

        u2 = User.objects.create_user(username='sampledoctor2', password='pass1234', first_name='Ahmed', last_name='Khan', email='ahmed.khan@example.com')
        doctor2 = Doctor.objects.create(user=u2, specialty=pediatrics, available_days="Tue, Thu", available_hours="10am-4pm")

        u3 = User.objects.create_user(username='sampledoctor3', password='pass1234', first_name='Maria', last_name='Lopez', email='maria.lopez@example.com')
        doctor3 = Doctor.objects.create(user=u3, specialty=dermatology, available_days="Mon-Fri", available_hours="8am-2pm")

        # Create patient users and patients
        p1u = User.objects.create_user(username='samplepatient1', password='pass1234', first_name='John', last_name='Doe', email='john.doe@example.com')
        patient1 = Patient.objects.create(user=p1u, phone='123-456-7890', medical_history='No known allergies.')

        p2u = User.objects.create_user(username='samplepatient2', password='pass1234', first_name='Jane', last_name='Smith', email='jane.smith@example.com')
        patient2 = Patient.objects.create(user=p2u, phone='987-654-3210', medical_history='Diabetic.')

        # Create appointments
        appt1 = Appointment.objects.create(doctor=doctor1, patient=patient1, date=date.today(), time_slot=time(9,0), notes="Routine check-up", confirmed=True)
        appt2 = Appointment.objects.create(doctor=doctor2, patient=patient2, date=date.today(), time_slot=time(10,30), notes="Pediatric consultation", confirmed=False)
        appt3 = Appointment.objects.create(doctor=doctor3, patient=patient1, date=date.today(), time_slot=time(11,0), notes="", confirmed=True)

        # Create prescriptions
        Prescription.objects.create(appointment=appt1, medication_details="Aspirin 81mg daily")
        Prescription.objects.create(appointment=appt3, medication_details="Hydrocortisone cream twice daily")

        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!'))
