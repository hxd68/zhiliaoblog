import random
import string
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.http.response import JsonResponse
from django.shortcuts import render,redirect,reverse
from django.views.decorators.http import require_http_methods
from .forms import RegisterForm,LoginForm
from .models import CaptchaModel
from django.contrib.auth import get_user_model,login,logout

User = get_user_model()

# Create your views here.
@require_http_methods(['GET','POST'])
def zllogin(request):
    if request.method == 'GET':
        return render(request , 'login.html')
    else:
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            remember = form.cleaned_data.get('remember')
            user = User.objects.filter(email=email).first()
            if user and user.check_password(password):
                # 登录
                login(request, user)
                # 如果没有点记住我 ，那么就要设置session的过期时间为0，即浏览器关闭就要过期
                if not remember:
                    request.session.set_expiry(0)
                # 如果点击了，那么就什么都不做，使用默认的2周过期时间
                return redirect('/')
            else:
                print("邮箱或密码错误！")
                # form.add_error('email', '邮箱或密码错误！')
                # return render(request, 'login.html', {'form': form})
                return redirect(reverse('zlauth:login'))
def zllogout(request):
    logout(request)
    return redirect('/')

@require_http_methods(['GET','POST'])
def register( request):
    if request.method == 'GET':
        return render(request , 'register.html')
    else:
        form = RegisterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            User.objects.create_user(email=email,username=username,password=password)
            return redirect(reverse('zlauth:login'))
        else:
            print(form.errors)
            # 重新跳转到登录界面
            return redirect(reverse('zlauth:register'))
            # return render(request,'register.html',context={"form":form})
def send_email_captcha(request):
    email = request.GET.get('email')
    if not email:
        return JsonResponse({'code':400 , 'message':'必须传递邮箱！'})
    # 生成随机的4位数验证码
    captcha = "".join(random.sample(string.digits,4))
    # 存到数据库中
    CaptchaModel.objects.update_or_create(email=email,defaults={'captcha':captcha})
    send_mail("知了博客注册验证码",message=f"您的注册验证码是：{captcha}",recipient_list=[email],from_email=None)
    return JsonResponse({'code':200 , 'message':'邮箱验证码发送成功！'})