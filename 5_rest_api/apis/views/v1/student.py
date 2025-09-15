from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

from ...models import Student
from ...serializers import (
    StudentSerializer, StudentDetailSerializer
)
from ...filters import StudentFilter

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.select_related("classroom", "classroom__school").all()
    filter_backends = [DjangoFilterBackend]
    filterset_class = StudentFilter

    def get_serializer_class(self):
        if self.action == "retrieve":
            return StudentDetailSerializer
        return StudentSerializer