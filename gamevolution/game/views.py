from django.http import HttpResponse
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import render
from .models import Category, Creator, Game
from django.shortcuts import redirect, render, get_object_or_404
from .forms import ReviewForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
menu = [

    {'title': 'Главная', 'url_name': 'home'}

]

def index(request):
    game = Game.objects.order_by('-time_create').all()[:7]
    category = Category.objects.all()[:7]
    creator = Creator.objects.all()[:7]

    param = {
        'menu': menu,
        'games': game,
        'categorys': category,
        'creators': creator,
        'title': 'Главная Страница'
    }
    return render(request, 'games/index.html', context=param )


def events(request): 

    
    param = {
        'menu': menu, 
        'categorys': category,
        'title': "Новый год на GamEvol!",
    }

    return render(request, 'games/event.html', context=param)

def show_game(request, game_id): 
    game = get_object_or_404(Game, pk=game_id)
    creator = Creator.objects.all()[:7]
    
    reviews = game.reviews.all()



    if request.method == 'POST': 
        if request.user.is_authenticated: 
            form = ReviewForm(request.POST)
            if form.is_valid(): 
                review = form.save(commit=False)
                reviews.game = game 
                review.author = request.user 
                review.save()
                return redirect('details_game')
            
    else: 
        form = ReviewForm()


    param = {
        'menu': menu, 
        'title': game.title, 
        'game': game,
        'creators': creator,
        'form': form, 
    }

    return render(request, 'games/details_game.html', context=param)





def category(request, category_id): 
    category = get_object_or_404(Category, pk=category_id)
    category_filter = Game.objects.filter(category=category) 

    
    param = {
        'menu': menu, 
        'title': category.name, 
        'category': category,
        'category_filters':  category_filter
    }

    return render(request, 'games/category.html', context=param)


def about(request):
    game_count = Game.objects.filter(is_published=True).count()
    creator_count = Creator.objects.count()
    category_count = Category.objects.count()
    creator = Creator.objects.all()

    param = {
        'menu': menu,
        'title': 'О сайте', 
        'game_count': game_count,
        'creator_count': creator_count,
        'creators': creator,
        'category_count': category_count,
    }
    return render(request, 'games/about.html', context=param)

def game_all(request):
    game_all = Game.objects.order_by('-time_create').select_related('creator').all()

    paginator = Paginator(game_all, 7)

    page_number = request.GET.get('page')

    try: 
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    category = Category.objects.all()

    param = {
        'menu': menu,
        'page_obj': page_obj, 
        'categorys': category,
        'title': 'Все игры'
    }
    return render(request, 'games/includes/game_all.html', context=param )



def creator_show(request, creator_id): 
    creator = get_object_or_404(Creator, pk=creator_id)
    creator_filter = Game.objects.filter(creator=creator) 

    param = {
        'creator_filters': creator_filter,
        'menu': menu, 
        'title': creator.first_name, 
        'creator': creator, 
    }
    return render(request, 'games/creator.html', context=param)


class SingUpView(CreateView): 
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/singup.html'