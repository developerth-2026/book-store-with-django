from django import template



my_filter = template.Library()



@my_filter.filter
def fullname(user):
    return f'{user.first_name} {user.last_name}'