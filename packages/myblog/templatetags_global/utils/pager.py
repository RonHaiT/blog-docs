from django.core.paginator import Paginator
from django.http import QueryDict


class Pagination:
    def __init__(self, request, queryset, page_size=10, page_param="page",enable_jump_to_page=True):
        self.query_dict = request.GET.copy()
        self.query_dict._mutable = True  # 解锁 QueryDict 的写权限

        self.page_param = page_param
        self.queryset = queryset.order_by('-created')
        self.paginator = Paginator(self.queryset, page_size)
        self.current_page = self._get_current_page(request)
        self.page_obj = self.paginator.get_page(self.current_page)
        self.enable_jump_to_page = enable_jump_to_page  # 控制跳转功能开关

    def _get_current_page(self, request):
        try:
            return int(request.GET.get(self.page_param, 1))
        except (TypeError, ValueError):
            return 1

    def get_page_urls(self, show_range=1):
        total_pages = self.paginator.num_pages
        current_page = self.current_page

        # 页码列表
        urls = []

        # 添加首页
        self.query_dict[self.page_param] = 1
        urls.append({"is_ellipsis": False, "num": 1, "url": f"?{self.query_dict.urlencode()}"})

        # 添加前面的省略号
        if current_page > show_range + 2:
            urls.append({"is_ellipsis": True, "num": None})

        # 计算中间页码范围
        start_page = max(2, current_page - show_range)
        end_page = min(total_pages - 1, current_page + show_range)

        for num in range(start_page, end_page + 1):
            self.query_dict[self.page_param] = num
            urls.append({"is_ellipsis": False, "num": num, "url": f"?{self.query_dict.urlencode()}"})

        # 添加后面的省略号
        if current_page < total_pages - show_range - 1:
            urls.append({"is_ellipsis": True, "num": None})

        # 添加尾页
        if total_pages > 1:
            self.query_dict[self.page_param] = total_pages
            urls.append({"is_ellipsis": False, "num": total_pages, "url": f"?{self.query_dict.urlencode()}"})

        return urls

    def get_context(self):
        context = {
            "is_first_page": self.page_obj.number == 1,
            "is_last_page": self.page_obj.number == self.paginator.num_pages,
            "current_page": self.page_obj.number,
            "total_pages": self.paginator.num_pages,
            "page_urls": self.get_page_urls(),
            "has_previous": self.page_obj.has_previous(),
            "has_next": self.page_obj.has_next(),
            "previous_url": f"?{self._build_url(self.page_obj.previous_page_number())}" if self.page_obj.has_previous() else None,
            "next_url": f"?{self._build_url(self.page_obj.next_page_number())}" if self.page_obj.has_next() else None,
            "first_url": f"?{self._build_url(1)}",
            "last_url": f"?{self._build_url(self.paginator.num_pages)}",
            "enable_jump_to_page": self.enable_jump_to_page,  # 传递跳转功能开关状态
        }
        return context

    def _build_url(self, page):
        self.query_dict[self.page_param] = page
        return self.query_dict.urlencode()
