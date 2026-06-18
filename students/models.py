from django.db import models
from django.conf import settings


class Lecturer(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.full_name


class Course(models.Model):
    code = models.CharField(max_length=20)
    name = models.CharField(max_length=200)
    lecturer = models.ForeignKey(Lecturer, on_delete=models.SET_NULL, null=True, blank=True, related_name='courses')

    def __str__(self):
        return f"{self.code} - {self.name}"


class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=200, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.full_name or self.user.username


class CourseRegistration(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='registrations')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='registrations')
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'course')
        ordering = ['-registered_at']

    def __str__(self):
        return f"{self.student} registered for {self.course}"


class Result(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='results')
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True)
    score = models.FloatField()
    max_score = models.FloatField(default=100)
    date = models.DateField(auto_now_add=True)

    @property
    def percentage(self):
        if self.max_score:
            return round((self.score / self.max_score) * 100, 2)
        return 0

    def __str__(self):
        return f"{self.student} - {self.course} : {self.score}"
