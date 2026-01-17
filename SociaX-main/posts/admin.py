from django.contrib import admin
from.models import Post, Comment, Like

# Register your models here.

admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Like)

admin.site.site_header='Goodbuddies-site administartion'
admin.site.site_title='Goodbuddies-site administartion'
admin.site.index_title='Admin panel'
