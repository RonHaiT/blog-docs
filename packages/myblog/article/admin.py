from django.contrib import admin
from .models import *

admin.site.site_title = '博客管理后台'
admin.site.site_header = '博客管理'


@admin.register(ArticleCategory)
class ArticleCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'id', 'user', 'background_color']

    # 根据当前用户名设置数据访问权限
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.filter(user_id=request.user.id)

    # 新增或修改数据时，设置外键可选值
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'user':
            id = request.user.id
            kwargs["queryset"] = MyUser.objects.filter(id=id)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(ArticleTag)
class ArticleTagAdmin(admin.ModelAdmin):
    list_display = ['name', 'id', 'user', 'background_color']

    # 根据当前用户名设置数据访问权限
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.filter(user_id=request.user.id)

    # 新增或修改数据时，设置外键可选值
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'user':
            id = request.user.id
            kwargs["queryset"] = MyUser.objects.filter(id=id)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(ArticleInfo)
class ArticleInfoAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'author', 'word_count', 'reading_time', 'article_photo', 'created',
                    'updated']

    def save_model(self, request, obj, form, change):
        # 每次保存时重新计算 description
        if obj.content:
            # 去掉 Markdown 标记，提取第一个 # 前的文本作为描述
            text = re.sub(r'[\*\-\+\#\[\]\(\)\!\(\)]', '', obj.content)  # 去掉 *、-、+、#、[]、() 等
            match = re.match(r'(.*?)\n', text)  # 提取第一个换行前的文本
            if match:
                obj.description = match.group(1).strip()  # 获取描述内容并去除两端空白字符
            else:
                obj.description = text.strip()[:255]  # 如果没有换行符，截取前 255 字符作为描述
        # 调用父类的 save 方法保存对象
        super().save_model(request, obj, form, change)

    # 根据当前用户名设置数据访问权限
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.filter(author_id=request.user.id)

    # 新增或修改数据时，设置外键可选值
    def formfield_for_manytomany(self, db_field, request, **kwargs):
        if db_field.name == 'article_tag':
            id = request.user.id
            kwargs["queryset"] = ArticleTag.objects.filter(user_id=id)
        return super().formfield_for_manytomany(db_field, request, **kwargs)

    # 新增或修改数据时，设置外键可选值
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'author':
            id = request.user.id
            kwargs["queryset"] = MyUser.objects.filter(id=id)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    class Media:
        css = {
            'all': ('article/css/custom_admin.css',)  # 替换为你 CSS 文件的路径
        }


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['article', 'commentator', 'content', 'created']

    # 根据当前用户名设置数据访问权限
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.filter(article__author__id=request.user.id)

    # 新增或修改数据时，设置外键可选值
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'article':
            id = request.user.id
            kwargs["queryset"] = Comment.objects.filter(article__author__id=id)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(FriendLink)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['name', 'logo', 'link', 'des', 'created', 'updated']
