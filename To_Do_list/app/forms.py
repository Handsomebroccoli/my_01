from flask_wtf import FlaskForm  # 这是Flask的表单基类
from wtforms import StringField, TextAreaField, SelectField, SubmitField # 各种表单字段
from wtforms.validators import DataRequired, Length  # 验证器


class TodoForm(FlaskForm):
    # 事项名称字段
    name = StringField('事项名称', validators=[
        DataRequired(message='请输入事项名称'),  # 必填验证
        Length(1, 50, message='名称长度应在1-50字符之间')  # 长度验证
    ])

    # 事项内容字段
    content = TextAreaField('事项内容', validators=[
        DataRequired(message='请输入事项内容'),
        Length(1, 200, message='内容长度应在1-200字符之间')
    ])

    # 优先级选择字段
    priority = SelectField('优先级', choices=[
        ('high', '高优先级'),
        ('medium', '中优先级'),
        ('low', '低优先级')
    ], default='medium')  # 默认值

    # 提交按钮
    submit = SubmitField('添加')

