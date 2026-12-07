from django.db import models
from datetime import date


def next_teacher_id():
    year = date.today().year
    prefix = f'TC-{year}-'
    previous_ids = Teacher.objects.filter(teacher_id__startswith=prefix).values_list('teacher_id', flat=True)
    next_number = max(
        (int(value.rsplit('-', 1)[-1]) for value in previous_ids if value.rsplit('-', 1)[-1].isdigit()),
        default=10,
    ) + 1
    return f'{prefix}{next_number:03d}'


class Teacher(models.Model):
    teacher_id = models.CharField(max_length=20, unique=True, editable=False)
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=120)
    contact_number = models.CharField(max_length=30, blank=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def save(self, *args, **kwargs):
        if not self.teacher_id:
            self.teacher_id = next_teacher_id()
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.teacher_id} — {self.first_name} {self.last_name}'
