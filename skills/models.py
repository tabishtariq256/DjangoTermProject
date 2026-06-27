from django.db import models

class Skill(models.Model):
    skill_name = models.CharField(max_length=100)
    proficiency = models.IntegerField(help_text="Enter value from 1 to 100")

    def __str__(self):
        return self.skill_name