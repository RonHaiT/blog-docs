from django import template

register = template.Library()


@register.inclusion_tag("pagination.html")
def render_pagination(pagination):
    """
    渲染分页组件
    :param pagination: 分页上下文数据（Pagination.get_context()）
    :return: 模板上下文
    """
    return {"pagination": pagination}
