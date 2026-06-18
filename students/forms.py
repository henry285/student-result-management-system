from django import forms
from .models import StudentProfile, Result, CourseRegistration


class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ('full_name', 'avatar', 'bio')


class ResultForm(forms.ModelForm):
    class Meta:
        model = Result
        fields = ('course', 'score', 'max_score')


class CourseRegistrationForm(forms.ModelForm):
    class Meta:
        model = CourseRegistration
        fields = ('course',)
        widgets = {
            'course': forms.Select(attrs={'class': 'form-select'})
        }
