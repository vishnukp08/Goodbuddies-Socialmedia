from django.contrib import admin
from .models import Profile,Relationship
# Register your models here.

admin.site.register(Profile)
admin.site.register(Relationship)

admin.site.site_header='Goodbuddies-site administartion'
admin.site.site_title='Goodbuddies-site administartion'
admin.site.index_title='Admin panel'
