from django.contrib import admin
from .models import Profile
from .models import Project
from .models import Skill
from .models import Certificate
from .models import Resume 
from .models import ContactMessage

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display=['name','email','phone']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display=['title','category','status','duration']
    list_filter=['category','status']
    search_fields=['title','technologies']

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display=['skillname','category']
    

@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display=['certificate_name','organization']
    search_fields=['certificate_name','organization']

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display=['id']

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display=['name','email','subject']
    search_fields=['name','email','subject']