from .serializerz import HospitalSerializer
from rest_framework import viewsets
from .models import Hospital

class HospitalViewSet(viewsets.ModelViewSet):
    queryset = Hospital.objects.all()
    serializer_class = HospitalSerializer