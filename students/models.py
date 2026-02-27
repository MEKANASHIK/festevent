from django.db import models


class Student(models.Model):
    """Store student information with certificate hyperlinks for PromptCraft 2026."""
    timestamp = models.DateTimeField()
    email = models.EmailField(max_length=255)
    name = models.CharField(max_length=255)
    roll_no = models.CharField(max_length=50, unique=True)
    date_of_joining = models.CharField(max_length=50)
    assessment_completed = models.CharField(max_length=10)
    certificate_link = models.URLField(max_length=500, blank=True, null=True)
    completion_date = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['roll_no']

    def __str__(self):
        return f"{self.roll_no} - {self.name}"

    def get_certificate_hypertext_name(self):
        """Generate hypertext certificate name: ROLLNO_XX_CERTIFICATE"""
        return f"{self.roll_no}_CERTIFICATE"

    def get_direct_certificate_link(self):
        """Convert Google Drive link to direct viewable format."""
        if self.certificate_link and 'drive.google.com' in self.certificate_link:
            # Extract file ID from the link
            if '/open?id=' in self.certificate_link:
                file_id = self.certificate_link.split('/open?id=')[-1]
                return f"https://drive.google.com/file/d/{file_id}/preview"
            elif '/file/d/' in self.certificate_link:
                return self.certificate_link
        return self.certificate_link
