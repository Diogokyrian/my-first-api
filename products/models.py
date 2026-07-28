from django.db import models

# Create your models here.
 
class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.__class__.__name__} (ID: {self.pk})"
    class Meta:
        abstract = True

    
class Hospital(BaseModel):
    name = models.CharField(max_length=255, help_text="Enter the name of the hospital")
    description = models.TextField(
        blank=True, null=True, help_text="Enter a brief description of the hospital"
    )

    def __str__(self):
        return f"Hospital: {self.name} (ID: {self.pk})"

    class Meta:
        verbose_name = "Hospital"
        verbose_name_plural = "Hospitals"
        ordering = ["name"]     