from django.db import models


class PledgeSemester(models.Model):
    SEASON_CHOICES = [
        ('Spring', 'Spring'),
        ('Fall', 'Fall'),
    ]

    season = models.CharField(max_length=10, choices=SEASON_CHOICES, default='Fall')
    year   = models.IntegerField(default=2025)
    name   = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ['-year', 'season']
        indexes = [
            models.Index(fields=['year'], name='idx_semester_year'),
        ]

    def __str__(self):
        if self.name:
            return self.name
        return f"{self.season} {self.year}"


class Person(models.Model):
    STATUS_CHOICES = [
        ('Pledge', 'Pledge'),
        ('Active', 'Active'),
    ]

    first_name      = models.CharField(max_length=50)
    last_name       = models.CharField(max_length=50)
    email           = models.EmailField(unique=True)
    status          = models.CharField(max_length=10, choices=STATUS_CHOICES)
    major           = models.CharField(max_length=50, blank=True)
    pledge_semester = models.ForeignKey(
        PledgeSemester,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    class Meta:
        ordering = ['last_name', 'first_name']
        indexes = [
            models.Index(fields=['status'], name='idx_person_status'),
            models.Index(fields=['pledge_semester'], name='idx_person_semester'),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"