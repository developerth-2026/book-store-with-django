from django.contrib import admin
from . import models


@admin.register(models.Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'title' ,'author','slug', 'status' , 'is_featured' , 'views']
    list_display_links = ['id' , 'title']
    list_editable = ['status' , 'is_featured']
    list_filter = ['status', 'is_featured']
    search_fields = ['title' , 'content']
    list_per_page = 3
    ordering = ['-views']
    
    

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name' , 'color' , 'icon' , 'order' , 'is_active']
    list_editable = ['order' , 'is_active' , 'color']
admin.site.register(models.Category, CategoryAdmin)




class ContactAdmin(admin.ModelAdmin):
    list_display = ['id', 'name' , 'email' , 'is_approved']
    list_editable = ['is_approved']
admin.site.register(models.Contact , ContactAdmin)


class CommentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name' , 'email']
admin.site.register(models.Comment, CommentAdmin)

class OrderAdmin(admin.ModelAdmin):
    list_display = ['first_name' , 'last_name' , 'email']
admin.site.register(models.Order ,OrderAdmin )   
