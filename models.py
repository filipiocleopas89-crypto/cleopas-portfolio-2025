from django.db import models

class Profile(models.Model):
    naran_completu = models.CharField("Naran kompletu", max_length=120)
    profisaun = models.CharField("Títulu ka profisaun", max_length=120, blank=True)
    fotografia = models.ImageField("Fotografia perfil", upload_to="profile/", blank=True, null=True)
    introdusaun = models.TextField("Introdusaun badak", blank=True)
    biografia = models.TextField("Biografia", blank=True)
    data_moris = models.DateField("Data moris (opsionál)", blank=True, null=True)
    fatin_moris = models.CharField("Fatin moris", max_length=150, blank=True)
    email = models.EmailField("Email", blank=True)
    telefone = models.CharField("Telefone", max_length=40, blank=True)
    deskrisaun = models.TextField("Deskrisaun kona-ba an rasik", blank=True)

    class Meta:
        verbose_name = "Perfil"
        verbose_name_plural = "Perfil"

    def __str__(self):
        return self.naran_completu

class Education(models.Model):
    instituisaun = models.CharField("Naran instituisaun", max_length=180)
    nivel = models.CharField("Nivel edukasaun", max_length=120)
    tinan_hahu = models.PositiveIntegerField("Tinan hahú")
    tinan_remata = models.PositiveIntegerField("Tinan remata", blank=True, null=True)
    deskrisaun = models.TextField("Deskrisaun", blank=True)

    class Meta:
        ordering = ["-tinan_hahu"]

    def __str__(self):
        return f"{self.instituisaun} - {self.nivel}"

class Skill(models.Model):
    naran = models.CharField("Naran skill", max_length=100)
    nivel = models.PositiveSmallIntegerField("Nivel (0-100%)", default=70)
    kategoria = models.CharField("Kategoria", max_length=80, blank=True)

    class Meta:
        ordering = ["naran"]

    def __str__(self):
        return self.naran

class Project(models.Model):
    naran = models.CharField("Naran projetu", max_length=180)
    deskrisaun = models.TextField("Deskrisaun projetu")
    fotografia = models.ImageField("Fotografia projetu", upload_to="projects/", blank=True, null=True)
    teknolojia = models.CharField("Teknolojia ne'ebé uza", max_length=250, blank=True)
    link = models.URLField("Link projetu", blank=True)

    class Meta:
        ordering = ["naran"]

    def __str__(self):
        return self.naran

class Experience(models.Model):
    instituisaun = models.CharField("Naran instituisaun/empresa", max_length=180)
    kargu = models.CharField("Kargu servisu", max_length=150)
    data_hahu = models.DateField("Data hahú")
    data_remata = models.DateField("Data remata", blank=True, null=True)
    deskrisaun = models.TextField("Deskrisaun esperiénsia", blank=True)

    class Meta:
        ordering = ["-data_hahu"]

    def __str__(self):
        return f"{self.kargu} - {self.instituisaun}"

class ContactMessage(models.Model):
    naran = models.CharField("Naran visitante", max_length=120)
    email = models.EmailField("Email visitante")
    assuntu = models.CharField("Assuntu", max_length=180)
    mensajen = models.TextField("Mensajen")
    data = models.DateTimeField("Data simu", auto_now_add=True)
    lian = models.BooleanField("Lee ona", default=False)

    class Meta:
        ordering = ["-data"]
        verbose_name = "Mensajen kontaktu"
        verbose_name_plural = "Mensajen kontaktu"

    def __str__(self):
        return f"{self.naran} - {self.assuntu}"
