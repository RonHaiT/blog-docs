from django.shortcuts import render
from django.http import Http404
from .models import *
from account.models import MyUser
import markdown
from templatetags_global.utils.pager import Pagination
from django.core.cache import cache
from django.db.models import Count
from django.urls import reverse
from collections import defaultdict
from django.shortcuts import get_object_or_404


def about_me_context(request):
    try:
        user = MyUser.objects.get(username='along')  # 仅查询 username 字段
        username = user.username
    except MyUser.DoesNotExist:
        user = None  # 设置 user 的默认值
        username = '未知用户'

    # 缓存标签、分类和日志数量
    tag_count = cache.get_or_set('tag_count', ArticleTag.objects.count, 60 * 60)
    category_count = cache.get_or_set('category_count', ArticleCategory.objects.count, 60 * 60)
    article_count = cache.get_or_set('article_count', ArticleInfo.objects.count, 60 * 60)

    about_content = {
        'user': user,
        'username': username,
        'tags': ArticleTag.objects.all(),
        'categories': ArticleCategory.objects.all(),
        'friends': FriendLink.objects.all(),
        'tag_count': tag_count,
        'category_count': category_count,
        'article_count': article_count,
    }

    return {'about_content': about_content}


def about(request):
    return render(request, 'about.html')


def post_list(request):
    queryset = ArticleInfo.objects.select_related('category').all()
    pagination = Pagination(request, queryset, page_size=10, enable_jump_to_page=False)
    post_list = pagination.page_obj.object_list

    context = {
        "post_list": post_list,  # 当前页的数据
        "pagination": pagination.get_context(),  # 分页数据
    }
    return render(request, 'post_list.html', context)


def post_detail(request, pk):
    try:
        post_obj = ArticleInfo.objects.get(pk=pk)
        # 缓存键
        cache_key = f'post_{post_obj.id}_viewed'

        # 检查缓存是否存在
        if not cache.get(cache_key):  # 如果缓存中没有该文章的访问记录
            # 更新阅读量
            post_obj.reading += 1
            post_obj.save(update_fields=['reading'])  # 只更新 reading 字段

            # 设置缓存，缓存5分钟（300秒） 缓存1个小时3600
            cache.set(cache_key, True, timeout=3600)
        extensions = [
            'markdown.extensions.extra',
            'markdown.extensions.codehilite',
            'markdown.extensions.toc',  # 自动生成目录
        ]

        html_content = markdown.markdown(post_obj.content, extensions=extensions)
        html_content = html_content.replace('<img alt="" src=', '<img alt="" style="width: 50%;" src=')
        html_content = html_content.replace('/></p>', '/></p></br>')

        context = {
            "post_obj": post_obj,
            "html_content": html_content,
        }
    except ArticleInfo.DoesNotExist:
        raise Http404("Post does not exist")
    return render(request, "post_detail.html", context)


def category_list(request):
    """分类页面"""
    category_list = ArticleCategory.objects.select_related('category').annotate(
        article_count=Count('articles')
    ).values('id', 'name', 'article_count')  # 仅提取必要字段
    # 添加 URL 动态生成
    for category in category_list:
        category['url'] = reverse('category_detail', args=[category['name']])  # 动态生成 URL
    categories_count = ArticleCategory.objects.count()
    context = {
        'category_list': category_list,  # 包含每个分类及其文章数量
        'categories': categories_count,  # 包含每个分类及其文章数量
    }
    return render(request, "categories.html", context)


def category_detail(request, category_name):
    """分类详情页面"""
    try:
        category = get_object_or_404(ArticleCategory, name__iexact=category_name.replace('-', ' '))
        articles = ArticleInfo.objects.filter(category=category).order_by('-created')
    except ArticleCategory.DoesNotExist:
        articles = []
        category = None

    # 按年份分组
    articles_by_year = defaultdict(list)
    for article in articles:
        articles_by_year[article.created.year].append(article)
    print(dict(articles_by_year))
    context = {
        'category': category_name,
        'articles_by_year': dict(articles_by_year),  # 转换为普通字典以便在模板中使用
    }
    return render(request, "category_detail.html", context)


def tag_list(request):
    """标签页面"""
    tag_list = ArticleTag.objects.annotate(
        article_count=Count('tag')
    )

    tags = []
    for tag in tag_list:
        tags.append({
            'id': tag.id,
            'name': tag.name,
            'font_size': tag.font_size,
            'url': reverse('tag_detail', args=[tag.name]),  # 使用 slugify 转换 name
        })

    tags_count = ArticleTag.objects.count()
    context = {
        'tag_list': tags,
        'tags_count': tags_count,
    }
    return render(request, "tags.html", context)


def tag_detail(request, tag_name):
    """分类详情页面"""
    print(tag_name)

    try:
        tag = ArticleTag.objects.get(name=tag_name)
        articles = tag.tag.all().order_by('-created')
    except ArticleCategory.DoesNotExist:
        articles = []
        tag = None

    # 按年份分组
    articles_by_year = defaultdict(list)
    for article in articles:
        articles_by_year[article.created.year].append(article)

    context = {
        'tag': tag,
        'articles_by_year': dict(articles_by_year),  # 转换为普通字典以便在模板中使用
    }
    return render(request, "tag_detail.html", context)
