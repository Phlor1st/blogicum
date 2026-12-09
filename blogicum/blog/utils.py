from django.core.paginator import Paginator

POSTS_PER_PAGE = 10


def paginate(queryset, request, per_page=POSTS_PER_PAGE):
    """Вернуть страницу объектов по номеру из параметра ?page=."""
    paginator = Paginator(queryset, per_page)
    return paginator.get_page(request.GET.get('page'))
