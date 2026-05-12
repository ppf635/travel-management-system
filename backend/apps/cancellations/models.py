from django.db import models
from apps.applications.models import Application, Participant
from apps.accounts.models import User


class Cancellation(models.Model):
    TYPE_CHOICES = [
        ('participant', '参加者取消'),
        ('application', '全单取消'),
    ]
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='cancellations', verbose_name='申请')
    participant = models.ForeignKey(Participant, on_delete=models.CASCADE, null=True, blank=True, verbose_name='参加者')
    type = models.CharField(max_length=15, choices=TYPE_CHOICES, verbose_name='取消类型')
    total_paid = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='已支付总额')
    fee_rate = models.DecimalField(max_digits=4, decimal_places=2, verbose_name='手续费比例')
    fee_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='手续费金额')
    refund_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='退款金额')
    cancelled_at = models.DateTimeField(auto_now_add=True, verbose_name='取消时间')
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='操作人')

    class Meta:
        verbose_name = '取消记录'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.get_type_display()} - {self.application.name}'
