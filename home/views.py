from django.shortcuts import render , get_object_or_404 , redirect
from blog.models import Post , Category , Contact , Comment , Order
from django.contrib.auth.models import User
from django.core.exceptions import ObjectDoesNotExist
from django.db.models import Count , Sum , Q , F
from django.contrib.auth import login , logout , authenticate , aauthenticate
from blog.forms import Postform
from django.contrib.auth.decorators import login_required 
from django.views.decorators.http import require_POST
from django.contrib import messages


def home(request):
    posts = Post.objects.filter(status = 'published').order_by('-id')
    latest_post = posts.latest('id')
    posts = posts.exclude(id = latest_post.id)
    top_authors = (
                    User.objects
                   .annotate(post_count = Count('posts' , filter = Q(posts__status = 'published')))
                   .filter(post_count__gt = 0)
                   .order_by('-post_count')
                   )
    
    total_posts = Post.objects.count()
    total_authors = User.objects.count()
    total_views = Post.objects.aggregate(Sum('views'))['views__sum']
    
    # categories = Category.objects.filter(is_active = True).order_by('order')
    categories = Category.objects.annotate(post_count = Count('posts')).filter(post_count__gt = 0)
    q = request.GET.get('search' , '').strip()
    if q:
        result = Post.objects.filter(Q(title__icontains = q) | Q( content__icontains = q))
        return render(request , 'result.html' , {'result': result , 'q':q})
    
    
    messages = Contact.objects.filter(is_approved = True).order_by('-id')[:3]
    
    
    if request.method == 'POST':
        
        n = request.POST.get('name')
        e = request.POST.get('email')
        s = request.POST.get('subject')
        m = request.POST.get('message')
        if n and m :
            Contact.objects.create(
                                name = n,
                                email = e,
                                subject = s,
                                message = m,)
        return redirect('home')
        
    
    
    
    
    return render(request , 'index.html' , {
                                            'latest_post': latest_post,
                                            'posts': posts,
                                            'top_authors': top_authors,
                                            'total_posts': total_posts ,
                                            'total_authors': total_authors,
                                            'total_views':  total_views ,
                                            'categories':categories,
                                            'messages':messages,
                                           
                                            })




def post_detail(request , slug):
    post = get_object_or_404(Post , slug = slug)
    comments = post.comments.all()
    post.views += 1
    post.save()
    
    if request.method == 'POST':
        n = request.POST.get('name')
        e = request.POST.get('email')
        m = request.POST.get('message')
        
        Comment.objects.create(
            post = post,
            name = n,
            email = e,
            message = m
        )
        return redirect ('post_detail' , slug = post.slug)
    
    return render(request , 'post_detail.html' , {'post':post,
                                                  'comments':comments,
                                                  })
    
    
    

def profile(request , pk):
    user = User.objects.get(id = pk)
    user_posts = user.posts.filter(status = 'published')
    user_posts_count = user_posts.count()
    total_views = user_posts.aggregate(Sum('views'))['views__sum']
    context = {
        'user':user,
        'user_posts': user_posts,
        'user_posts_count': user_posts_count,
        'total_views': total_views,
    }
    return render(request , 'profile.html' , context)

def register(request):
    if request.method == 'POST':
        u = request.POST.get('username').strip()
        p = request.POST.get('password').strip()
        if User.objects.filter(username = u).exists():
            return render(request , 'register.html', {'error':'نام کاربری قبلا ثبت شده است'})
        if u and p:
            User.objects.create_user(username = u,password=p )
            return redirect('user_login')
    return render(request , 'register.html')

def user_login(request):
    if request.method == 'POST':
            u = request.POST.get('username').strip()
            p = request.POST.get('password').strip()
            user = authenticate(request, username=u,password=p)
            if user is not None:
                login(request , user)
                return redirect('home')
    return render(request , 'login.html')

def user_logout(request):
    logout(request)
    return redirect('home')



@login_required
def new(request):
    if request.method =='POST':
        form = Postform(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.auther = request.user
            post.save()
        form = Postform()   
    else:
        form = Postform    
    return render (request , 'new.html' , {'form':form})

def post_delete(request, pk):
    post = get_object_or_404(Post, id=pk)

    if post.author != request.user:
        return render(request, 'alert.html', status=403)

    if request.method == 'POST':
        post.delete()
        return redirect('home')
    return render(request, 'post_delete.html', {'post': post})
    
@login_required
def post_update(request, pk):
    post = get_object_or_404(Post, id=pk)

    if post.author != request.user:
        return render(request, 'alert.html', status=403)

    if request.method == 'POST':
        form = Postform(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_detail', slug=post.slug)
    else:
        form = Postform(instance=post)

    return render(request, 'post_update.html', {'post': post, 'form': form})


def cart_detail(request):
    cart = request.session.get('cart', {})
    posts_in_cart = []
    total_price = 0   
    for post_id, quantity in cart.items():
        post = get_object_or_404(Post, id=post_id)
        subtotal = 0
        subtotal = post.price * quantity
        posts_in_cart.append({
             "post": post,
            "quantity": quantity,
            "subtotal": subtotal,
        })
         
        total_price += subtotal
    return render(request,"cart_detail.html",{"posts_in_cart": posts_in_cart,
                                              "total_price" :total_price
                                              })




def add_to_cart(request , pk):
    post = get_object_or_404(Post , pk=pk)
    
    cart = request.session.get('cart', {})
    if str(post.id) in cart:

        cart[str(post.id)] += 1

    else:

        cart[str(post.id)] = 1
    request.session['cart'] = cart
    return redirect('cart_detail')

@require_POST
def remove_one_from_cart(request, pk):
    cart = request.session.get("cart", {})
    post_id = str(pk)

    if post_id in cart:
        if cart[post_id] > 1:
            cart[post_id] -= 1
        else:
            del cart[post_id]

    request.session["cart"] = cart

    return redirect("cart_detail")

def remove_from_cart(request, product_id):
    cart = request.session.get("cart", {})
    post_id = str(product_id)

    if post_id in cart:
        del cart[post_id]

    request.session["cart"] = cart
    return redirect("cart_detail")

@require_POST

def add_one_to_cart(request, product_id):

    cart = request.session.get("cart", {})

    post_id = str(product_id)

    if post_id in cart:

        cart[post_id] += 1

    request.session["cart"] = cart

    request.session.modified = True

    return redirect("cart_detail")

def checkout(request):
    cart = request.session.get('cart' , {})
    
    if not cart :
        return redirect('cart_detail')
    
    total = 0
    
    for post_id , quantity in cart.items():
        post = get_object_or_404(Post , id = post_id)
        total += post.price * quantity
        
    if request.method == "POST":

        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        address = request.POST.get("address")
        
        
        Order.objects.create(

            first_name=first_name,

            last_name=last_name,

            email=email,

            address=address,

            total_price=total,

        )

        request.session["cart"] = {}

        messages.success(

            request,

            f"سفارش {first_name} با موفقیت ثبت شد. مبلغ کل: {total:,} تومان"

        )    
        return redirect("home")

    return render(request, "checkout.html", {

        "cart": cart,

        "total": total,

    })
    
    
def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    posts = category.posts.filter(status='published').order_by('-id')
    return render(request, 'category_detail.html', {
        'category': category,
        'posts': posts,
    })