from django.db import models
from django.utils import timezone
from account.models import MyUser
from mdeditor.fields import MDTextField
from random import randint
import markdown
import re


class ArticleCategory(models.Model):
    """文章分类"""
    id = models.AutoField(primary_key=True)
    name = models.CharField('分类名称', max_length=500, unique=True)
    user = models.ForeignKey(MyUser, on_delete=models.CASCADE, verbose_name='用户')
    background_color = models.CharField(
        '背景颜色',
        max_length=7,  # 用于存储颜色代码（如 #FFFFFF）
        default='#4CAF50',  # 默认浅灰色
        help_text='选择分类的背景颜色，例如 #FF5733'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '文章分类'
        verbose_name_plural = '文章分类'
        db_table = 'rh_category'


class ArticleTag(models.Model):
    """文章标签"""
    id = models.AutoField(primary_key=True)
    name = models.CharField('标签名称', max_length=500, unique=True)
    user = models.ForeignKey(MyUser, on_delete=models.CASCADE, verbose_name='用户')
    font_size = models.PositiveIntegerField('字体大小', default=12)  # 默认字体大小为 12
    background_color = models.CharField(
        '背景颜色',
        max_length=7,  # 用于存储颜色代码（如 #FFFFFF）
        default='#4CAF50',  # 默认浅灰色
        help_text='选择分类的背景颜色，例如 #FF5733'
    )

    def save(self, *args, **kwargs):
        if not self.font_size:  # 如果没有设置字体大小，则随机生成
            self.font_size = randint(12, 24)  # 随机生成 12 到 24 的字体大小
        super().save(*args, **kwargs)  # 保存模型

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '文章标签'
        verbose_name_plural = '文章标签'
        db_table = 'rh_tag'


class ArticleInfo(models.Model):
    """文章内容"""
    author = models.ForeignKey(MyUser, on_delete=models.CASCADE, verbose_name='用户')
    title = models.CharField('标题', max_length=200)
    content = MDTextField(verbose_name='内容')
    description = models.CharField('描述', max_length=255, blank=True)

    article_photo = models.ImageField('文章图片', blank=True, upload_to='images/article/')
    reading = models.IntegerField('阅读量', default=0)
    liking = models.IntegerField('点赞量', default=0)
    word_count = models.IntegerField('字数', default=0, editable=False)
    reading_time = models.CharField('阅读时间', max_length=50, blank=True, editable=False)

    created = models.DateTimeField('创建时间', default=timezone.now)
    updated = models.DateTimeField('更新时间', auto_now=True)
    tag = models.ManyToManyField(ArticleTag, blank=True, related_name='tag', verbose_name='文章标签')
    category = models.ForeignKey(ArticleCategory, on_delete=models.CASCADE, related_name='articles',
                                 verbose_name='文章分类')

    def __str__(self):
        return self.title

    def calculate_word_count(self):
        """计算文章字数"""
        # 将 Markdown 转为 HTML
        html_content = markdown.markdown(self.content, extensions=['extra', 'codehilite', 'toc'])
        # 移除 HTML 标签，只保留纯文本
        text = re.sub(r'<[^>]+>', '', html_content)
        text = text.strip()

        # 统计中文字符数
        chinese_count = len(re.findall(r'[\u4e00-\u9fff]', text))
        # 统计英文字符和数字数
        non_chinese_count = len(re.findall(r'[a-zA-Z0-9]+', text))

        total_word_count = chinese_count + non_chinese_count  # 总字数

        # 如果字数大于等于 1000，显示为 "xxxK"，否则直接显示字数
        return total_word_count

    def format_word_count(self):
        """将字数格式化为 'K' 或直接显示数字"""
        total_word_count = self.word_count
        if total_word_count >= 1000:
            return f"{total_word_count // 1000}K"
        return str(total_word_count)  # 小于1000则直接显示字数

    def calculate_reading_time(self):
        """根据字数计算阅读时间"""
        words = self.word_count
        if words <= 0:
            return "少于1分钟"
        # 假设每分钟阅读 300 字
        minutes = words / 300
        if minutes < 1:
            return "<1分钟"
        return f"~{round(minutes)}分钟"

    def save(self, *args, **kwargs):
        """每次保存时，更新字数和阅读时间"""
        self.word_count = self.calculate_word_count()  # 更新字数
        self.reading_time = self.calculate_reading_time()  # 更新阅读时间
        super(ArticleInfo, self).save(*args, **kwargs)

    class Meta:
        verbose_name = '博文管理'
        verbose_name_plural = '博文管理'
        db_table = 'rh_article'


class Comment(models.Model):
    """文章评论"""
    article = models.ForeignKey(ArticleInfo, on_delete=models.CASCADE, verbose_name='所属文章')
    commentator = models.CharField('评论用户', max_length=90)
    content = models.TextField('评论内容')
    created = models.DateTimeField('创建时间', auto_now_add=True)

    def __str__(self):
        return self.article.title

    class Meta:
        verbose_name = '评论管理'
        verbose_name_plural = '评论管理'
        db_table = 'rh_comment'


class FriendLink(models.Model):
    """友情链接"""
    name = models.CharField('网站名称', max_length=100)
    logo = models.ImageField('网站logo', blank=True, upload_to='images/friend/')
    des = models.CharField('网站说明', max_length=256, blank=True, null=True)
    link = models.URLField('网站链接', max_length=200)
    created = models.DateTimeField('创建时间', default=timezone.now)
    updated = models.DateTimeField('更新时间', auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '友链管理'
        verbose_name_plural = '友链管理'
        db_table = 'rh_friend'
