from django.contrib import admin
from .models import Specialty, Doctor, Patient, Appointment, Prescription

admin.site.register(Specialty)
admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Appointment)
admin.site.register(Prescription)
