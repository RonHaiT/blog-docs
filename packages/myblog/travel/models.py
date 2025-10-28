from django.db import models
from django.utils import timezone
from mdeditor.fields import MDTextField


class Travel(models.Model):
    title = models.CharField(verbose_name='旅行标题', max_length=100)
    url = models.URLField(verbose_name='url地址')
    desc = models.CharField(verbose_name='描述信息', max_length=255)
    content = MDTextField(verbose_name='内容')
    travel_photo = models.ImageField('旅行图片', blank=True, upload_to='images/travel/')
    created = models.DateTimeField('创建时间', default=timezone.now)
    updated = models.DateTimeField('更新时间', auto_now=True)
    # 新增字段
    is_top = models.BooleanField(default=False, verbose_name='是否置顶')
    level = models.IntegerField(default=5, choices=[(i, str(i)) for i in range(1, 11)], verbose_name='等级')

    def save(self, *args, **kwargs):
        if self.url and not self.url.endswith("&high_quality=1&danmaku=1&autoplay=0"):
            self.url += "&high_quality=1&danmaku=1&autoplay=0"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = '旅行管理'
        verbose_name_plural = '旅行管理'
        db_table = 'rh_travel'
