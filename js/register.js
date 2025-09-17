$(function () {
    function bindCaptchaBtnClick() {
        $("#captcha-btn").click(function (event) {
            let $this = $(this);
            let email = $("input[name='email']").val();
            if (!email) {
                alert("请输入邮箱");
                return;
            }

            // 发送获取验证码的请求
            // 使用绝对路径避免路径解析错误
            $.ajax('/auth/captcha?email=' + email, {
                method: 'GET',
                success: function (res) {
                    if (res.code === 200) {
                        alert("验证码已发送，请查收");
                    } else {
                        alert(res['message']);
                    }
                },
                error: function () {
                    alert("发送验证码失败，请重试");
                }
            });

            // 禁用按钮并开始倒计时
            $this.prop('disabled', true);

            // 修改为标准的60秒倒计时
            let countdown = 60;
            let timer = setInterval(function () {
                if (countdown <= 0) {
                    $this.text("获取验证码");
                    $this.prop('disabled', false);
                    // 清掉计时器
                    clearInterval(timer);
                    // 重新绑定点击事件
                    bindCaptchaBtnClick();
                } else {
                    $this.text(countdown + "秒后重新获取");
                    countdown--;
                }
            }, 1000);
        });
    }

    bindCaptchaBtnClick();
});
