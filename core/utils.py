"""Вспомогательные функции проекта."""

from django.core.paginator import Paginator


ITEMS_PER_PAGE = 12


def paginate(request, queryset, items_per_page=ITEMS_PER_PAGE):
    """Пагинация queryset."""
    paginator = Paginator(queryset, items_per_page)
    page_number = request.GET.get('page')
    return paginator.get_page(page_number)
