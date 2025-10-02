from django.contrib import admin
from .models import *
admin.site.register([Employee,Order,Client,OrderItem,Product])