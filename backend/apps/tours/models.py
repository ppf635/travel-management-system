from django.db import models
from apps.routes.models import Route


class TourGroup(models.Model):
    STATUS_CHOICES = [
        ('open', '开放报名'),
        ('full', '名额已满'),
        ('departed', '已出发'),
        ('cancelled', '已取消'),
    ]
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='tour_groups', verbose_name='路线')
    code = models.CharField(max_length=50, unique=True, verbose_name='旅游团代码')
    departure_date = models.DateField(verbose_name='出发日期')
    application_deadline = models.DateField(verbose_name='申请截止日期')
    max_capacity = models.IntegerField(verbose_name='名额上限')
    adult_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='大人价格')
    child_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='小孩价格')
    discount_info = models.JSONField(default=dict, blank=True, verbose_name='优惠措施')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='open', verbose_name='状态')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '旅游团'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.code} - {self.route.name}'
