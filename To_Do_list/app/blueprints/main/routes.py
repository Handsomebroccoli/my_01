from functools import wraps

from bson import ObjectId
from flask import render_template, request, redirect, url_for, flash, session
from app.models.main_model import get_all_list, create_list, delete_list_by_id
from app.blueprints.main import main_bp
from app.forms import TodoForm


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('请先登录', 'error')
            return redirect(url_for('user.login'))
        return f(*args, **kwargs)

    return decorated_function


@main_bp.route('/')    # 首页 - 显示所有待办事项
@login_required  # 添加登陆检查
def index():
    """首页 - 只显示待办事项"""
    user_id = session.get('user_id')  # 获取当前用户ID
    todos = get_all_list(user_id)  # 只获取当前用户的事项
    return render_template('main/index.html', t=todos)

# 添加待办事项 - 显示表单和处理提交
@main_bp.route('/add', methods=['GET', 'POST'])  # 允许GET和POST
@login_required  # 添加登陆检查
def add_todo():
    """添加待办事项页面"""
    form = TodoForm()

    if form.validate_on_submit():
        # 使用表单的数据（已经自动验证过了）
        user_id = session.get('user_id')  # 获取当前用户ID
        create_list(form.name.data,
                    form.content.data,
                    form.priority.data,
                    user_id)  # 关联当前用户
        flash('待办事项添加成功！', 'success')
        return redirect(url_for('main.index'))  # 添加成功后返回首页

    # GET请求或验证失败：显示添加页面
    return render_template('main/add.html', form=form)

# routes.py (main_bp 部分) - 确保路由正确定义
@main_bp.route('/delete/<todo_id>', methods=['POST'])
@login_required
def delete_todo(todo_id):  # 函数名必须是 delete_todo
    user_id = session.get('user_id')
    delete_list_by_id(todo_id, user_id)
    flash('待办事项已删除', 'success')
    return redirect(url_for('main.index'))
