from django.db import models
from django.contrib.auth.models import AbstractUser
from mdeditor.fields import MDTextField

class MyUser(AbstractUser):
    name = models.CharField('姓名', max_length=50, default='匿名用户')
    introduce = models.TextField('简介', default='暂无介绍')
    company = models.CharField('公司', max_length=100, default='暂无信息')
    profession = models.CharField('职业', max_length=100, default='暂无信息')
    address = models.CharField('住址', max_length=100, default='暂无信息')
    telephone = models.CharField('电话', max_length=11, default='暂无信息')
    wx = models.CharField('微信', max_length=50, default='暂无信息')
    qq = models.CharField('QQ', max_length=50, default='暂无信息')
    wb = models.CharField('微博', max_length=100, default='暂无信息')
    photo = models.ImageField('头像', blank=True, upload_to='images/user/')

    # 设置返回值
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '用户管理'
        verbose_name_plural = verbose_name
        db_table = 'rh_user'


class Banner(models.Model):
    title = models.CharField(max_length=255, verbose_name='标题')
    description = models.TextField(verbose_name='描述', blank=True, null=True)
    image = models.ImageField(upload_to='banners/', verbose_name='Banner 图片')
    url = models.URLField(verbose_name='跳转链接', blank=True, null=True)
    is_active = models.BooleanField(default=True, verbose_name='是否激活')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Banner'
        verbose_name_plural = 'Banners'
        db_table = 'rh_banner'


class UpdateLog(models.Model):
    title = models.CharField('更新标题', max_length=255)
    content = MDTextField('更新内容')
    date = models.DateField('更新日期', auto_now_add=True)

    def __str__(self):
        return f'{self.title} - {self.date}'

    class Meta:
        verbose_name = '更新日志'
        verbose_name_plural = '更新日志'
        db_table = 'rh_update_log'
