from django.shortcuts import render
from django.http import Http404


posts = [
    {
        'id': 0,
        'location': 'Остров отчаянья',
        'date': '30 сентября 1659 года',
        'category': 'travel',
        'text': 'Наш корабль, застигнутый в открытом море страшным штормом, '
                'потерпел крушение.',
    },
    # Добавьте остальные посты аналогично
]


def index(request):
    reversed_posts = list(reversed(posts))
    return render(request, 'blog/index.html', {'posts': reversed_posts})


def post_detail(request, id):
    post = None
    for p in posts:
        if p['id'] == id:
            post = p
            break

    if post is None:
        raise Http404("Пост не найден")

    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    context = {'category_slug': category_slug}
    return render(request, 'blog/category.html', context)
