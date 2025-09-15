from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

from ...models import Teacher
from ...serializers import (
    TeacherSerializer, TeacherDetailSerializer
)
from ...filters import TeacherFilter

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_class = TeacherFilter

    def get_queryset(self):
        qs = super().get_queryset()
        if self.action in ("list", "retrieve"):
            qs = qs.prefetch_related("classrooms", "classrooms__school")
        return qs

    def get_serializer_class(self):
        if self.action == "retrieve":
            return TeacherDetailSerializer
        return TeacherSerializer