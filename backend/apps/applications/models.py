from django.db import models
from apps.tours.models import TourGroup
from apps.accounts.models import User


class Application(models.Model):
    STATUS_CHOICES = [
        ('pending_participants', '待录入参加者'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    ]
    tour_group = models.ForeignKey(TourGroup, on_delete=models.CASCADE, related_name='applications', verbose_name='旅游团')
    # 申请责任人信息
    name = models.CharField(max_length=50, verbose_name='姓名')
    gender = models.CharField(max_length=5, verbose_name='性别')
    birth_date = models.DateField(verbose_name='出生日期')
    phone = models.CharField(max_length=20, verbose_name='电话')
    address = models.CharField(max_length=300, verbose_name='联系地址')
    email = models.EmailField(verbose_name='Email')
    postal_code = models.CharField(max_length=10, verbose_name='邮政编码')
    # 紧急联络
    emergency_contact_name = models.CharField(max_length=50, blank=True, verbose_name='紧急联络人')
    emergency_relation = models.CharField(max_length=20, blank=True, verbose_name='与本人关系')
    emergency_address = models.CharField(max_length=300, blank=True, verbose_name='紧急联络地址')
    emergency_phone = models.CharField(max_length=20, blank=True, verbose_name='紧急联络电话')
    # 人数与费用
    adult_count = models.IntegerField(verbose_name='成人数')
    child_count = models.IntegerField(verbose_name='小孩数')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='团费总价')
    deposit_ratio = models.DecimalField(max_digits=4, decimal_places=2, verbose_name='订金比例')
    deposit_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='订金金额')
    deposit_paid = models.BooleanField(default=False, verbose_name='订金已付')
    deposit_paid_at = models.DateTimeField(null=True, blank=True, verbose_name='订金支付时间')
    # 状态
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending_participants', verbose_name='状态')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='录入员工')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '旅游申请'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.name} - {self.tour_group.code}'


class Participant(models.Model):
    STATUS_CHOICES = [
        ('active', '有效'),
        ('cancelled', '已取消'),
    ]
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='participants', verbose_name='申请')
    name = models.CharField(max_length=50, verbose_name='姓名')
    gender = models.CharField(max_length=5, verbose_name='性别')
    birth_date = models.DateField(verbose_name='出生日期')
    phone = models.CharField(max_length=20, verbose_name='电话')
    address = models.CharField(max_length=300, verbose_name='联系地址')
    email = models.EmailField(verbose_name='Email')
    postal_code = models.CharField(max_length=10, verbose_name='邮政编码')
    is_applicant = models.BooleanField(default=False, verbose_name='申请责任人')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active', verbose_name='状态')

    class Meta:
        verbose_name = '参加者'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name
