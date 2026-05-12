from django.db import models
from apps.applications.models import Application
from apps.accounts.models import User


class BalanceNotice(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='balance_notices', verbose_name='申请')
    notice_code = models.CharField(max_length=50, unique=True, verbose_name='交款单编号')
    balance_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='余额')
    due_date = models.DateField(verbose_name='支付期限')
    generated_at = models.DateTimeField(auto_now_add=True, verbose_name='生成时间')
    printed_at = models.DateTimeField(null=True, blank=True, verbose_name='打印时间')
    printed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='打印人')
    is_paid = models.BooleanField(default=False, verbose_name='已支付')
    paid_at = models.DateTimeField(null=True, blank=True, verbose_name='支付时间')

    class Meta:
        verbose_name = '余额交款单'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.notice_code} - {self.application.name}'


class FinancialExport(models.Model):
    export_date = models.DateField(verbose_name='导出日期')
    data = models.JSONField(verbose_name='数据')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '财务导出'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'财务导出 {self.export_date}'
