class PatientRepository:
    def __init__(self, model):
        self.model = model

    def create(self, **kwargs):
        instance = self.model(**kwargs)
        instance.save()
        return instance

    def get_by_id(self, patient_id):
        return self.model.objects.filter(id=patient_id).first()

    def update(self, patient_id, **kwargs):
        patient = self.get_by_id(patient_id)
        if patient:
            for key, value in kwargs.items():
                setattr(patient, key, value)
            patient.save()
        return patient

    def delete(self, patient_id):
        patient = self.get_by_id(patient_id)
        if patient:
            patient.delete()
            return True
        return False

    def get_all(self, tenant_id):
        return self.model.objects.filter(tenant_id=tenant_id)