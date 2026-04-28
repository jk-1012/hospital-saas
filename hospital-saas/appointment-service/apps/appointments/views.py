from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from .models import Appointment
from .serializers import AppointmentSerializer
from .services import AppointmentService

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        appointment = AppointmentService.create_appointment(serializer.validated_data)
        return Response(AppointmentSerializer(appointment).data, status=status.HTTP_201_CREATED)

    def list(self, request, *args, **kwargs):
        appointments = AppointmentService.get_all_appointments()
        serializer = self.get_serializer(appointments, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None, *args, **kwargs):
        appointment = AppointmentService.get_appointment(pk)
        if appointment is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(appointment)
        return Response(serializer.data)

    def update(self, request, pk=None, *args, **kwargs):
        appointment = AppointmentService.get_appointment(pk)
        if appointment is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(appointment, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated_appointment = AppointmentService.update_appointment(appointment, serializer.validated_data)
        return Response(AppointmentSerializer(updated_appointment).data)

    def destroy(self, request, pk=None, *args, **kwargs):
        appointment = AppointmentService.get_appointment(pk)
        if appointment is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        AppointmentService.delete_appointment(appointment)
        return Response(status=status.HTTP_204_NO_CONTENT)