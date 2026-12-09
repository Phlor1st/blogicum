from django.core.paginator import Paginator
from django.db.models import Count
from django.utils import timezone

POSTS_PER_PAGE = 10


def filter_published(posts):
    """Оставить только посты, которые видны всем посетителям."""
    return posts.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    )


def add_comment_count(posts):
    """Добавить число комментариев и упорядочить от новых к старым."""
    return posts.annotate(
        comment_count=Count('comments')
    ).order_by('-pub_date')


def paginate(queryset, request, per_page=POSTS_PER_PAGE):
    """Вернуть страницу объектов по номеру из параметра ?page=."""
    paginator = Paginator(queryset, per_page)
    return paginator.get_page(request.GET.get('page'))
