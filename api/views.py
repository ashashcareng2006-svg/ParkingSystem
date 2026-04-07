from rest_framework import generics
from .models import StudentVehicle
from .serializers import StudentVehicleSerializer

class VehicleListAPIView(generics.ListAPIView):
    # This gets all vehicles and shows the most recently updated ones first
    queryset = StudentVehicle.objects.all().order_by('-last_updated')
    serializer_class = StudentVehicleSerializer