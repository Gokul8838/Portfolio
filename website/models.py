from django.db import models

class Profile(models.Model):
    name=models.CharField(max_length=100)
    designation=models.CharField(max_length=255)
    profile_image=models.ImageField(upload_to='profile/')
    about=models.TextField()
    email=models.EmailField()
    phone=models.CharField(max_length=20)
    github=models.URLField(blank=True)
    linkedin=models.URLField(blank=True)
    address=models.CharField(max_length=200)

    def __str__(self):
        return self.name
    

class Project(models.Model):
    CATEGORY_CHOICES=[
        ('Web Development','Web Development'),
        ('Machine Learning','Machine Learning'),
        ('Deep Learning','Deep Learning'),
        ('Artificial Intelligence','Artificial Intelligence'),
        ('Data Science','Data Science'),
    ]  
    STATUS_CHOICES = [
        ('Completed','Completed'),
        ('Ongoing','Ongoing'),
    ]

    title=models.CharField(max_length=200)
    description=models.TextField()
    technologies=models.CharField(max_length=300,help_text="python, django, SQLite")
    category=models.CharField(max_length=50,choices=CATEGORY_CHOICES)
    duration=models.CharField(max_length=100)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES)
    
    def __str__(self):
        return self.title
    

class Skill(models.Model):
    CATEGORY= [ 
        ('Programming','Programming'),
        ('Web Development','Web Development'),
        ('Database','Database'),
        ('Machine Learning','Machine Learning'),
        ('Tools','Tools'),
        ('Frameworks', 'Frameworks')
    ]

    skillname=models.CharField(max_length=100)
    category=models.CharField(max_length=50,choices=CATEGORY)

    def __str__(self):
        return self.skillname
    

class Certificate(models.Model):
    certificate_name=models.CharField(max_length=200)
    organization=models.CharField(max_length=150)
    certificate_image=models.ImageField(upload_to='certificates/')

    def __str__(self):
        return self.certificate_name
    

class Resume(models.Model):
    resume=models.FileField(upload_to='resume/')

    def __str__(self):
        return "Resume"
    

class ContactMessage(models.Model):
    name=models.CharField(max_length=200)
    email=models.EmailField()
    subject=models.CharField(max_length=200)
    message=models.TextField()

    def __str__(self):
        return self.name

