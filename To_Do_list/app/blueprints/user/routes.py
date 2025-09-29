from flask import request, redirect, url_for, render_template, flash, session
from app.models.user_model import find_by_username, register_user, verify_password
from app.blueprints.user import user_bp




@user_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')  # 从前端拿到用户输入的数据
        password = request.form.get('password')

        if not username or not password:
            flash('用户名和密码不能为空', 'error')
            return render_template('users/login.html')

        user = find_by_username(username)  # 创建变量接收调用查询数据库函数获取前端的username
        if not user:
            flash('用户名不存在', 'error')
            return render_template('users/login.html')

        if verify_password(user['password'], password):
            session['user_id'] = str(user['_id'])
            session['username'] = user['username']
            flash('登录成功！', 'success')
            return redirect(url_for('main.index'))
        else:
            flash('密码错误', 'error')
            return render_template('users/login.html')

    return render_template('users/login.html')


@user_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # 使用统一的字段名
        username = request.form.get('username')
        password = request.form.get('password')

        if not username or not password:
            flash('用户名和密码不能为空', 'error')
            return render_template('users/register.html')

        if find_by_username(username):
            flash('用户名已存在', 'error')
            return render_template('users/register.html')

        register_user(username, password)
        flash('注册成功！请登录', 'success')
        return redirect(url_for('main.index'))

    return render_template('users/register.html')

@user_bp.route('/logout')
def logout():
    session.clear()
    flash('您已成功退出登录', 'success')
    return redirect(url_for('user.login'))  # 退出后跳转到登录页



