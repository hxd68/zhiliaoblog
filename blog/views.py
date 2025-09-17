from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import render,redirect,reverse
from django.template.defaultfilters import title
from django.urls.base import reverse_lazy
from django.views.decorators.http import require_http_methods,require_POST,require_GET
from unicodedata import category

from .forms import PubBlogForm
from .models import BlogCategory,Blog,BlogComment
# Create your views here.
app_name = 'blog'
def index(request):
    blogs = Blog.objects.all()
    return render(request, 'index.html',context= {"blogs":blogs})
def blog_detail(request , blog_id):
    try:
        blog = Blog.objects.get(id=blog_id)
    except Exception as e:
        blog = None
    return render(request, 'blog_detail.html',context= {"blog":blog})
# @login_required(login_url=reverse_lazy("zlauth:login"))
# @login_required(login_url="/auth/login")

@login_required()
@require_http_methods(['GET','POST'])
def pub_blog(request):
    if request.method == 'GET':
        categories = BlogCategory.objects.all()
        return render(request, 'pub_blog.html',context= {"categories":categories})
    else:
        form = PubBlogForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data.get('title')
            content = form.cleaned_data.get('content')
            category_id = form.cleaned_data.get('category')
            blog = Blog.objects.create(title=title,content=content,author=request.user,category_id=category_id)
            return JsonResponse({"code":200,"message":"博客发布成功！","data":{"blog_id":blog.id}})
        else:
            print(form.errors)
            return JsonResponse({"code":400,"message":"参数错误！"})

@login_required()
@require_POST
def pub_comment(request):
    blog_id = request.POST.get('blog_id')
    content = request.POST.get('content')
    comment = BlogComment.objects.create(content=content,author=request.user,blog_id=blog_id)
    # 重新加载博客详情页
    return redirect(reverse('blog:blog_detail',kwargs={'blog_id':blog_id}))

@require_GET
def search(request):
    q = request.GET.get('q')
    blogs = Blog.objects.filter(Q(title__icontains=q)|Q(content__icontains=q)).all()
    return render(request, 'index.html',context= {"blogs":blogs})