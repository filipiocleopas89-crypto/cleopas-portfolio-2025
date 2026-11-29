from django.contrib import admin
from .models import Profile, Education, Skill, Project, Experience, ContactMessage

admin.site.site_header = "Portofóliu Pessoál | Administrasaun"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Jestaun kontéudu website"

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("naran_completu", "profisaun", "email")
    fieldsets = (
        ("Informasaun prinsipál", {"fields": ("naran_completu", "profisaun", "fotografia", "introdusaun")}),
        ("Informasaun About Me", {"fields": ("biografia", "data_moris", "fatin_moris", "email", "telefone", "deskrisaun")}),
    )

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("instituisaun", "nivel", "tinan_hahu", "tinan_remata")
    list_filter = ("nivel",)

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("naran", "kategoria", "nivel")
    list_filter = ("kategoria",)
    list_editable = ("nivel",)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("naran", "teknolojia")
    search_fields = ("naran", "deskrisaun")

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("instituisaun", "kargu", "data_hahu", "data_remata")

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("naran", "email", "assuntu", "data", "lian")
    list_filter = ("lian", "data")
    search_fields = ("naran", "email", "assuntu")
    readonly_fields = ("naran", "email", "assuntu", "mensajen", "data")
