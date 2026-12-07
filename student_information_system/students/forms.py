from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    first_name = forms.CharField(
        min_length=2,
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-control"}),
        error_messages={"min_length": "First name must be at least 2 characters."},
    )
    last_name = forms.CharField(
        min_length=2,
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-control"}),
        error_messages={"min_length": "Last name must be at least 2 characters."},
    )
    student_id = forms.CharField(
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "23-SC-0000"})
    )
    course = forms.ChoiceField(
        choices=[
            ("", "Select a course"),
            ("BSIT", "BSIT"),
            ("BSOA", "BSOA"),
            ("BSHM", "BSHM"),
        ],
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    year_level = forms.TypedChoiceField(
        choices=[
            ("", "Select a year level"),
            (1, "Year 1"),
            (2, "Year 2"),
            (3, "Year 3"),
            (4, "Year 4"),
        ],
        coerce=int,
        initial=1,
        widget=forms.Select(attrs={"class": "form-select"}),
    )

    class Meta:
        model = Student
        fields = [
            "last_name",
            "first_name",
            "middle_name",
            "age",
            "course",
            "email",
            "year_level",
            "student_id",
        ]
        widgets = {
            "middle_name": forms.TextInput(attrs={"class": "form-control"}),
            "age": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        course_options = {"BSIT", "BSOA", "BSHM"}
        course_options.update(
            Student.objects.exclude(course="")
            .values_list("course", flat=True)
            .distinct()
        )
        current_course = getattr(self.instance, "course", "")
        if current_course:
            course_options.add(current_course)

        self.fields["course"].choices = [("", "Select a course")] + [
            (course, course) for course in sorted(course_options)
        ]

    def clean_year_level(self):
        year_level = self.cleaned_data["year_level"]

        if year_level < 1 or year_level > 4:
            raise forms.ValidationError(
                "Year level must be between 1 and 4."
            )

        return year_level
