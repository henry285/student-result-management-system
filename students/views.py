from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.db.models import Avg, ExpressionWrapper, F, FloatField, Count
from .models import StudentProfile, Result, Course, Lecturer, CourseRegistration
from .forms import StudentProfileForm, ResultForm, CourseRegistrationForm


def ensure_default_courses():
    lecturers = []
    default_lecturers = [
        ('Dr. Aminah Bello', 'amina@example.com'),
        ('Prof. Chike Okonkwo', 'chike@example.com'),
        ('Dr. Funke Ade', 'funke@example.com'),
        ('Dr. Aisha Musa', 'aisha@example.com'),
        ('Prof. Ibrahim Sani', 'ibrahim@example.com'),
    ]
    for full_name, email in default_lecturers:
        lecturer, _ = Lecturer.objects.get_or_create(full_name=full_name, defaults={'email': email})
        lecturers.append(lecturer)

    default_courses = [
        ('CC101', 'Cloud Computing'),
        ('CM102', 'Computer Maths'),
        ('SQV103', 'Software Quality and Verification'),
        ('ML104', 'Machine Learning'),
        ('AM105', 'Automata'),
    ]
    for index, (code, name) in enumerate(default_courses):
        lecturer = lecturers[index % len(lecturers)]
        course, created = Course.objects.get_or_create(code=code, defaults={'name': name, 'lecturer': lecturer})
        if not created and course.lecturer is None:
            course.lecturer = lecturer
            course.save()


@login_required
def dashboard(request):
    ensure_default_courses()
    profile, _ = StudentProfile.objects.get_or_create(user=request.user)
    results = profile.results.select_related('course', 'course__lecturer').all()
    registrations = profile.registrations.select_related('course', 'course__lecturer').all()
    total_registered = registrations.count()
    percentage_expr = ExpressionWrapper(
        F('score') * 100.0 / F('max_score'),
        output_field=FloatField()
    )
    avg = results.aggregate(avg_score=Avg(percentage_expr))['avg_score'] or 0
    courses = Course.objects.select_related('lecturer').annotate(registrations_count=Count('registrations'))

    context = {
        'profile': profile,
        'results': results,
        'registrations': registrations,
        'courses': courses,
        'total_registered': total_registered,
        'average': round(avg, 2),
    }
    return render(request, 'students/dashboard.html', context)


@login_required
def edit_profile(request):
    profile, _ = StudentProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('students:dashboard')
    else:
        form = StudentProfileForm(instance=profile)
    return render(request, 'students/profile_edit.html', {'form': form})


@login_required
def add_result(request):
    ensure_default_courses()
    profile, _ = StudentProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ResultForm(request.POST)
        if form.is_valid():
            res = form.save(commit=False)
            res.student = profile
            res.save()
            return redirect('students:dashboard')
    else:
        form = ResultForm()
    return render(request, 'students/add_result.html', {'form': form})


@login_required
def course_list(request):
    ensure_default_courses()
    courses = Course.objects.select_related('lecturer').annotate(registrations_count=Count('registrations'))
    return render(request, 'students/courses.html', {'courses': courses})


@login_required
def register_course(request):
    ensure_default_courses()
    profile, _ = StudentProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = CourseRegistrationForm(request.POST)
        form.fields['course'].queryset = Course.objects.exclude(registrations__student=profile)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.student = profile
            try:
                registration.save()
                return redirect('students:dashboard')
            except IntegrityError:
                form.add_error('course', 'You are already registered for this course.')
    else:
        form = CourseRegistrationForm()
        form.fields['course'].queryset = Course.objects.exclude(registrations__student=profile)
    return render(request, 'students/register_course.html', {'form': form})


@login_required
def lecturers(request):
    ensure_default_courses()
    lecturers = Lecturer.objects.prefetch_related('courses').all()
    return render(request, 'students/lecturers.html', {'lecturers': lecturers})


@login_required
def performance_data(request):
    profile, _ = StudentProfile.objects.get_or_create(user=request.user)
    results = profile.results.select_related('course').all()
    labels = [r.course.name if r.course else 'Course' for r in results]
    data = [r.percentage for r in results]
    return render(request, 'students/performance.html', {
        'labels': labels,
        'data': data,
        'average': round(sum(data)/len(data), 2) if data else 0,
    })
