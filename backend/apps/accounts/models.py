from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('receptionist', '前台接待'),
        ('collector', '催款员工'),
        ('accountant', '会计'),
        ('route_manager', '路线管理'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, verbose_name='角色')
    name = models.CharField(max_length=50, verbose_name='姓名')
    phone = models.CharField(max_length=20, blank=True, verbose_name='电话')

    class Meta:
        verbose_name = '用户'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.name}({self.get_role_display()})'
