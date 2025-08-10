from django.db import models
from django.contrib.auth.models import User

class Specialty(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialty = models.ForeignKey(Specialty, on_delete=models.CASCADE)
    available_days = models.CharField(max_length=100)  # e.g. "Mon, Wed, Fri"
    available_hours = models.CharField(max_length=50)  # e.g. "9am-3pm"

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.specialty.name}"

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    medical_history = models.TextField(blank=True)

    def __str__(self):
        return self.user.get_full_name()

class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date = models.DateField()
    time_slot = models.TimeField()
    notes = models.TextField(blank=True)
    confirmed = models.BooleanField(default=False)

    class Meta:
        unique_together = ('doctor', 'date', 'time_slot')

    def __str__(self):
        return f"Appt with {self.doctor} for {self.patient} on {self.date} at {self.time_slot}"

class Prescription(models.Model):
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE)
    medication_details = models.TextField()

    def __str__(self):
        return f"Prescription for {self.appointment}"
