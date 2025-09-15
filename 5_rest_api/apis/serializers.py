from rest_framework import serializers
from .models import School, Classroom, Teacher, Student

# These are serializers in Python for School, Classroom, Teacher, and Student models.
class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = ["id", "name", "short_name", "address"]


class ClassroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classroom
        fields = ["id", "school", "grade", "section"]


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ["id", "first_name", "last_name", "gender", "classrooms"]


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ["id", "first_name", "last_name", "gender", "classroom"]


# These are serializers in a Django REST framework project for handling data related to schools,
# classrooms, teachers, and students.
class _TeacherBriefSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ["id", "first_name", "last_name", "gender"]


class _StudentBriefSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ["id", "first_name", "last_name", "gender"]


class ClassroomDetailSerializer(serializers.ModelSerializer):
    teachers = _TeacherBriefSerializer(many=True, read_only=True)
    students = _StudentBriefSerializer(many=True, read_only=True)

    school = SchoolSerializer(read_only=True)

    class Meta:
        model = Classroom
        fields = ["id", "school", "grade", "section", "teachers", "students"]


class SchoolDetailSerializer(serializers.ModelSerializer):
    classroom_count = serializers.SerializerMethodField()
    teacher_count = serializers.SerializerMethodField()
    student_count = serializers.SerializerMethodField()

    class Meta:
        model = School
        fields = [
            "id", "name", "short_name", "address",
            "classroom_count", "teacher_count", "student_count"
        ]

    def get_classroom_count(self, obj: School) -> int:
        return obj.classrooms.count()

    def get_teacher_count(self, obj: School) -> int:
        return Teacher.objects.filter(classrooms__school=obj).distinct().count()

    def get_student_count(self, obj: School) -> int:
        return Student.objects.filter(classroom__school=obj).count()


class TeacherDetailSerializer(serializers.ModelSerializer):
    classrooms = ClassroomSerializer(many=True, read_only=True)

    class Meta:
        model = Teacher
        fields = ["id", "first_name", "last_name", "gender", "classrooms"]


class StudentDetailSerializer(serializers.ModelSerializer):
    classroom = ClassroomSerializer(read_only=True)

    class Meta:
        model = Student
        fields = ["id", "first_name", "last_name", "gender", "classroom"]
