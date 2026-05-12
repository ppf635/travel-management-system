from datetime import date
from decimal import Decimal


def calc_deposit_ratio(departure_date):
    """计算订金比例"""
    days = (departure_date - date.today()).days
    if days >= 60:
        return Decimal('0.1')
    elif days >= 30:
        return Decimal('0.2')
    else:
        return Decimal('1.0')


def calc_due_date(departure_date, notice_date):
    """计算余额支付期限"""
    from datetime import timedelta
    default = departure_date - timedelta(days=30)
    if (notice_date - default).days < 10:
        return notice_date + timedelta(days=10)
    return default


def calc_cancel_fee_rate(departure_date, cancel_date=None):
    """计算取消手续费比例"""
    if cancel_date is None:
        cancel_date = date.today()
    days = (departure_date - cancel_date).days
    if days > 30:
        return Decimal('0')
    elif days >= 10:
        return Decimal('0.2')
    elif days >= 1:
        return Decimal('0.5')
    else:
        return Decimal('1.0')
