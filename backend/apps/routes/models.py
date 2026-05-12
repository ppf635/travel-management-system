from django.db import models


class Route(models.Model):
    name = models.CharField(max_length=200, verbose_name='路线名称')
    description = models.TextField(blank=True, verbose_name='路线描述')
    is_active = models.BooleanField(default=True, verbose_name='启用')
    adult_price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='大人价格')
    child_price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='小孩价格')
    discount_info = models.JSONField(default=dict, blank=True, verbose_name='优惠措施')
    price_published = models.BooleanField(default=False, verbose_name='价格已公开')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '旅游路线'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class PriceHistory(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='price_history', verbose_name='路线')
    adult_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='大人价格')
    child_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='小孩价格')
    discount_info = models.JSONField(default=dict, blank=True, verbose_name='优惠措施')
    published_at = models.DateTimeField(null=True, blank=True, verbose_name='公开时间')
    changed_at = models.DateTimeField(auto_now_add=True, verbose_name='变更时间')

    class Meta:
        verbose_name = '价格变更历史'
        verbose_name_plural = verbose_name
        ordering = ['-changed_at']

    def __str__(self):
        return f'{self.route.name} - v{self.id}'
