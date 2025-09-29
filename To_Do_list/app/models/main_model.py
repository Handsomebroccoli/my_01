from app.extensions import to_do_collection
from bson import ObjectId
from datetime import datetime


def get_all_list(user_id=None):
    """获取指定用户的所有待办事项"""
    if user_id:
        query = {'user_id': user_id}  # 只查询当前用户的待办事项
    else:
        query = {}

    todos = list(to_do_collection.find(query))
    for t in todos:  # 遍历列表中的字典对象，找到ObjectId转化为字符串_id
        t['_id'] = str(t['_id'])
    return todos


def create_list(name, content, priority='medium', user_id=None):  #
    """创建新待办事项"""
    return to_do_collection.insert_one({
        'name': name,  # 'name' 是数据库集合中的字段名字
        'content': content,
        'priority': priority,
        'user_id': user_id,  # 添加用户关联
        'completed': False,
        'created_at': datetime.now()
    })


def delete_list_by_id(todo_id, user_id=None):
    """删除待办事项，检查用户权限"""
    query = {'_id': ObjectId(todo_id)}
    if user_id:
        query['user_id'] = user_id  # 确保只能删除自己的待办事项

    return to_do_collection.delete_one(query)


def get_todo_by_id(todo_id, user_id=None):
    # 创建一个拿id的函数
    query = {'_id': ObjectId(todo_id)}
    if user_id:
        query['user_id'] = user_id  # 确保只能删除自己的事项
    return to_do_collection.delete_one(query)
