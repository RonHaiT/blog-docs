from django.shortcuts import render
from travel.models import Travel
from account.models import Banner, UpdateLog
from collections import defaultdict
import markdown


def index(request):
    travel_list = Travel.objects.filter(is_top=True).order_by('level')[:3]
    banners = Banner.objects.filter(is_active=True)
    show_buttons = len(banners) > 1
    content = {
        'travel_list': travel_list,
        'banners': banners,
        'show_buttons': show_buttons
    }
    return render(request, 'index.html', content)


def about(request):
    return render(request, 'about.html')


def update_log_view(request):
    logs = UpdateLog.objects.all().order_by('-date')  # 按日期降序排列

    # 按年份分组
    grouped_logs = defaultdict(list)
    for log in logs:
        grouped_logs[log.date.year].append({
            'title': log.title,
            'date': log.date,
            'content': markdown.markdown(
                log.content,
                extensions=[
                    'markdown.extensions.extra',
                    'markdown.extensions.codehilite',
                    'markdown.extensions.toc',
                ]
            )
        })

    context = {
        'grouped_logs': dict(grouped_logs),  # 转为普通字典，方便在模板中使用
    }
    return render(request, '../templatetags_global/../templates/update_log.html', context)


def custom_404_view(request, exception):
    """自定义 404 页面"""
    return render(request, 'errors/404.html', status=404)


def custom_500_view(request):
    """自定义 500 页面"""
    return render(request, 'errors/500.html', status=500)
