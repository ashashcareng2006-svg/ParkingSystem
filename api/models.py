from django.db import models

class VehicleStatus(models.Model):
    status_name = models.CharField(max_length=50, unique=True) # Active or Inactive

    def __str__(self):
        return self.status_name

class StudentVehicle(models.Model):
    student_number = models.CharField(max_length=50, unique=True)
    plate_number = models.CharField(max_length=20, unique=True)
    owner_name = models.CharField(max_length=200)
    # This links the vehicle to a status
    current_status = models.ForeignKey(VehicleStatus, on_delete=models.PROTECT)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.plate_number} - {self.owner_name}"