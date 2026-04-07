from rest_framework import serializers
from .models import StudentVehicle, VehicleStatus

class StudentVehicleSerializer(serializers.ModelSerializer):
    # This shows the word "Active" instead of a number ID
    status_display = serializers.CharField(source='current_status.status_name', read_only=True)

    class Meta:
        model = StudentVehicle
        fields = ['id', 'student_number', 'plate_number', 'owner_name', 'status_display', 'last_updated']