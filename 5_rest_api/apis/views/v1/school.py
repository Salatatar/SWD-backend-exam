from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

from ...models import School, Classroom
from ...serializers import (
    SchoolSerializer, SchoolDetailSerializer,
    ClassroomSerializer, ClassroomDetailSerializer,
)
from ...filters import SchoolFilter, ClassroomFilter

class SchoolViewSet(viewsets.ModelViewSet):
    queryset = School.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_class = SchoolFilter

    def get_serializer_class(self):
        if self.action == "retrieve":
            return SchoolDetailSerializer
        return SchoolSerializer


class ClassroomViewSet(viewsets.ModelViewSet):
    queryset = Classroom.objects.select_related("school").all()
    filter_backends = [DjangoFilterBackend]
    filterset_class = ClassroomFilter

    def get_queryset(self):
        qs = super().get_queryset()
        if self.action == "retrieve":
            qs = qs.prefetch_related("teachers", "students")
        return qs

    def get_serializer_class(self):
        if self.action == "retrieve":
            return ClassroomDetailSerializer
        return ClassroomSerializer