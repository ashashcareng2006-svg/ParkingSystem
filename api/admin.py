from django.contrib import admin
from .models import StudentVehicle, VehicleStatus # Important: both are imported

@admin.register(StudentVehicle)
class StudentVehicleAdmin(admin.ModelAdmin):
    list_display = ('plate_number', 'owner_name', 'current_status', 'last_updated')
    list_filter = ('current_status',)
    search_fields = ('plate_number', 'owner_name', 'student_number')

admin.site.register(VehicleStatus)