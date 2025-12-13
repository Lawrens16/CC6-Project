from django.db import models
from django.contrib.auth.models import User
from django.templatetags.static import static

class BaseModel(models.Model):
    date_added = models.DateTimeField(auto_now_add=True, db_index=True)
    date_modified = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class College(BaseModel):
    college_name = models.CharField(max_length=150)

    def __str__(self):
        return self.college_name

class Program(BaseModel):
    prog_name = models.CharField(max_length=150)
    college = models.ForeignKey('College', on_delete=models.CASCADE, related_name='programs')
    logo = models.CharField(
        max_length=255,
        blank=True,
        help_text="Relative path under static/ for the program logo",
    )

    def __str__(self):
        return self.prog_name

    @property
    def logo_url(self):
        logo_field = self.logo
        if hasattr(logo_field, "url"):
            try:
                if logo_field.url:
                    return logo_field.url
            except ValueError:
                pass
        if logo_field:
            path = str(logo_field)
            # If only a filename is stored (e.g. "MBS-LOGO.jpg"),
            # serve it from static/images/<filename>.
            if "/" not in path and not path.startswith("images/"):
                path = f"images/{path}"
            return static(path)
        # No explicit logo set: choose a logo based on program name.
        name = (self.prog_name or "").strip().upper()
        if name == "BS COMPUTER SCIENCE":
            return static("images/ACS-LOGO.png")
        if name == "BS INFORMATION TECHNOLOGY":
            return static("images/SITE-LOGO.jpg")
        if name == "BS MARINE BIOLOGY":
            return static("images/MBS-LOGO.jpg")
        if name == "BS MEDICAL BIOLOGY":
            return static("images/YBA-LOGO.jpg")
        if name == "BS ENVIRONMENTAL SCIENCE":
            return static("images/ESSA-LOGO.jpg")

        # Generic fallback logo.
        return static("images/SITE-LOGO.jpg")

    @property
    def name(self):
        return self.prog_name

class Tag(BaseModel):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Thesis(BaseModel):
    title = models.CharField(max_length=255)
    abstract = models.TextField()
    authors = models.CharField(max_length=255, help_text="Comma-separated list of authors")
    adviser = models.CharField(max_length=255, blank=True, null=True)
    year_submitted = models.IntegerField()
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='uploaded_theses')
    college = models.ForeignKey('College', on_delete=models.CASCADE, related_name='theses')
    program = models.ForeignKey('Program', on_delete=models.CASCADE, related_name='theses')
    panel_score = models.FloatField(blank=True, null=True)
    tags = models.ManyToManyField('Tag', blank=True, related_name='theses')
    pdf_file = models.FileField(upload_to='theses_pdf/', verbose_name="Thesis PDF File", blank=True)
    view_count = models.PositiveIntegerField(default=0)
    ss_paper_id = models.CharField(max_length=100, null=True, blank=True, unique=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Thesis"
        verbose_name_plural = "Theses"
