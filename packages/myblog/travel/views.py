from django.shortcuts import render
from .models import *
from templatetags_global.utils.pager import Pagination
from django.shortcuts import get_object_or_404


def travel_list(request):
    queryset = Travel.objects.all()
    pagination = Pagination(request, queryset, page_size=1, enable_jump_to_page=False)
    context = {
        "travel_list": pagination.page_obj.object_list,  # 当前页的数据
        "pagination": pagination.get_context(),  # 分页数据
    }
    return render(request, 'travel_list.html', context)


def travel_detail(request, pk):
    travel_detail = Travel.objects.filter(id=pk).first()

    context = {
        "travel_detail": travel_detail,  # 当前页的数据
    }
    return render(request, 'travel_detail.html', context)
