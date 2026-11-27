from django.db import models
from .user import User
from .category import Category

# Create your models here.
class Post(models.Model):
    title_id=models.AutoField(primary_key=True)#انا عملته بدل الموجود باي ديفولت عشان الافتراضلي لو محيت مثلا اول 10 ما برجع يعد من واحد بعد من رقم 11
    title=models.CharField(max_length=200)
    content=models.TextField()
    created_date=models.DateTimeField(auto_now_add=True)
    updated_date=models.DateTimeField(auto_now=True)
  
    author=models.ForeignKey(User,on_delete=models.CASCADE,related_name='posts',blank=True,null=True)
    categories= models.ManyToManyField(Category,related_name='posts',blank=True)
    def __str__(self):
     return self.title

    
       