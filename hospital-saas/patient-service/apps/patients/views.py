from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from .models import Patient
from .serializers import PatientSerializer
from .services import PatientService

class PatientViewSet(viewsets.ViewSet):
    def create(self, request):
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            patient = PatientService.create_patient(serializer.validated_data)
            return Response(PatientSerializer(patient).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def list(self, request):
        patients = PatientService.get_all_patients()
        serializer = PatientSerializer(patients, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        patient = PatientService.get_patient(pk)
        if patient is not None:
            serializer = PatientSerializer(patient)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def update(self, request, pk=None):
        patient = PatientService.get_patient(pk)
        if patient is not None:
            serializer = PatientSerializer(patient, data=request.data)
            if serializer.is_valid():
                updated_patient = PatientService.update_patient(patient, serializer.validated_data)
                return Response(PatientSerializer(updated_patient).data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        patient = PatientService.get_patient(pk)
        if patient is not None:
            PatientService.delete_patient(patient)
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)