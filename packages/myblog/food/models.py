from django.db import models


class Category(models.Model):
    """菜品分类"""
    name = models.CharField(max_length=100)  # 菜品分类，如汤菜、热菜、凉菜等
    description = models.TextField(blank=True, null=True)  # 分类描述

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '菜品分类'
        verbose_name_plural = verbose_name
        db_table = 'food_category'


class Tag(models.Model):
    """菜品标签"""
    name = models.CharField(max_length=100)  # 标签名，如“辣”，“素菜”，“清淡”等

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '菜品标签'
        verbose_name_plural = verbose_name
        db_table = 'food_tag'


class Spice(models.Model):
    """调料"""
    name = models.CharField(max_length=100)  # 调料名，如“酱油”，“盐”，“花椒”等
    description = models.TextField(blank=True, null=True)  # 调料的描述

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '菜品调料'
        verbose_name_plural = verbose_name
        db_table = 'food_spice'


class Dish(models.Model):
    """菜品"""
    name = models.CharField(max_length=255)  # 菜品名称
    ingredients = models.TextField()  # 材料
    preparation_method = models.TextField()  # 做菜方法
    cooking_time = models.IntegerField()  # 做菜时间（分钟）
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='dishes')  # 菜品分类（汤菜、热菜等）
    tags = models.ManyToManyField(Tag, related_name='dishes')  # 标签（如素菜，清淡等）
    spices = models.ManyToManyField(Spice, related_name='dishes')  # 调料（多个调料）
    image = models.ImageField(upload_to='dishes/', blank=True, null=True)  # 图片
    difficulty = models.CharField(max_length=100, choices=[('Easy', '简单'), ('Medium', '中等'), ('Hard', '困难')],
                                  default='Medium')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '做菜成品'
        verbose_name_plural = verbose_name
        db_table = 'food_dish'
