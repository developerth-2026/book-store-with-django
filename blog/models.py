from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length = 20 , verbose_name = 'نام دسته ')
    icon = models.CharField(max_length = 20 , help_text='این طوری باشه: fab fa-python' , default = 'fab fa-python')
    slug = models.SlugField(max_length=60, unique=True, allow_unicode=True, null=True, blank=True)
    color = models.CharField(max_length = 20)
    order = models.PositiveIntegerField(default = 0)
    is_active = models.BooleanField(default = False)
    create_at = models.DateTimeField(auto_now_add = True)
    update_at = models.DateTimeField(auto_now = True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'دسته بندی ها'
        verbose_name_plural = 'دسته بندی ها'
        
        

class Post(models.Model):
    STATUS_CHOICES = (
        ('published','منتشر شده'),
        ('draft','پیش نویس'),
    )
    title = models.CharField(max_length = 50)
    slug = models.SlugField(allow_unicode = True, null = True , blank = True)
    author = models.ForeignKey(User,
                               on_delete = models.PROTECT,
                               related_name = 'posts',
                               verbose_name = 'نویسنده',

                               )
    category = models.ForeignKey(Category,
                                 on_delete = models.SET_NULL,
                                 related_name = 'posts',
                                 verbose_name = 'دسته بندی',
                                 null = True,
                                 blank = True,
                                 )
    content = models.TextField()
    status = models.CharField(max_length = 50 , choices = STATUS_CHOICES , default = 'draft')
    is_featured = models.BooleanField(default = False)
    icon = models.CharField()
    date_create = models.DateTimeField(auto_now_add = True)
    date_update = models.DateTimeField(auto_now = True)
    views = models.PositiveIntegerField(default = 0 , blank = True , null = True)
    price = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f'{self.title}'

    class Meta:
            verbose_name = 'پست'
            verbose_name_plural = 'پست  ها'
    
    
    
class Contact(models.Model):
    name = models.CharField(max_length = 20 )
    email = models.EmailField()
    subject = models.CharField()
    message = models.TextField()
    is_approved = models.BooleanField(default = False)
    at_created = models.DateTimeField(auto_now_add = True) 
    
    def __str__(self):
         return self.name
     
class Comment(models.Model):
    post = models.ForeignKey(Post , on_delete= models.CASCADE , related_name= 'comments')     
    name = models.CharField(max_length = 20 )
    email = models.EmailField()
    subject = models.CharField()
    message = models.TextField()
    is_approved = models.BooleanField(default=False)
    at_created = models.DateTimeField(auto_now_add = True) 
    
    def __str__(self):
         return self.name
     
    class Meta :
            verbose_name = 'nazarat'  
            verbose_name_plural = 'nazarat ha'
            
class Order(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    address = models.TextField()
    total_price = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return f"{self.first_name} {self.last_name}"            