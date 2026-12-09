from django import forms
from .models import Student, Teacher

class StudentForm(forms.ModelForm):
    first_name = forms.CharField(
        min_length=2,
        max_length=100,
        error_messages={"min_length": "First name must be at least 2 characters."},
    )
    last_name = forms.CharField(
        min_length=2,
        max_length=100,
        error_messages={"min_length": "Last name must be at least 2 characters."},
    )
    student_id = forms.CharField(
        widget=forms.TextInput(attrs={"placeholder": "23-SC-0000"})
    )

    class Meta:
        model = Student
        fields = [
            'first_name',
            'middle_name',
            'last_name',
            'age',
            'course',
            'email',
            'year_level',
            'student_id',
            ]

    def clean_year_level(self):
        year_level = self.cleaned_data["year_level"]

        if year_level < 1 or year_level > 4:
            raise forms.ValidationError(
                "Year level must be between 1 and 4."
            )

        return year_level


class TeacherForm(forms.ModelForm):
    first_name = forms.CharField(min_length=2, max_length=100)
    last_name = forms.CharField(min_length=2, max_length=100)

    class Meta:
        model = Teacher
        fields = [
            'employee_id', 'first_name', 'middle_name', 'last_name',
            'email', 'subject', 'department',
        ]
