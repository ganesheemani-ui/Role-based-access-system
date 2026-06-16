from django.db import models

class CourseModel(models.Model):
    c_id=models.AutoField(primary_key=True)
    c_name=models.CharField(max_length=250,null=False)
    c_description=models.TextField(max_length=500)
    c_fee=models.FloatField()
    for_subscribed=models.BooleanField(default=False)
    
    c_image=models.ImageField(upload_to='c_images/',blank=True,null=True)
    
    c_video=models.FileField(upload_to='course_videos/',null=True,blank=True)
    
    def __str__(self):
        return self.c_name