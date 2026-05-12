from django.core.management.base import BaseCommand
from apps.accounts.models import User


class Command(BaseCommand):
    help = '创建默认用户（四种角色各一个）'

    def handle(self, *args, **kwargs):
        users = [
            ('receptionist', '前台接待', 'receptionist', '123456'),
            ('collector', '催款员工', 'collector', '123456'),
            ('accountant', '会计', 'accountant', '123456'),
            ('route_manager', '路线管理', 'route_manager', '123456'),
        ]
        for username, name, role, password in users:
            if not User.objects.filter(username=username).exists():
                User.objects.create_user(
                    username=username,
                    password=password,
                    name=name,
                    role=role,
                )
                self.stdout.write(f'创建用户: {username}')
        self.stdout.write('默认用户创建完成')
