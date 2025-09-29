from bson import ObjectId

from app.extensions import user_collection
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

# 注册新的用户
def register_user(username, password):
    hashed_password = generate_password_hash(password)
    # 用变量接收字典
    user_data = {
        'username': username,
        'password' : hashed_password,
        'created_at' : datetime.now(),
    }
    result = user_collection.insert_one(user_data)
    return result


    # return user_collection.insert_one({'username': username,
    #                                    'password': hashed_password,
    #                                    'created_at': datetime.now()
    #                                    })

# 根据用户id查找用户
def find_by_user_by_id(user_id):
    result = user_collection.find_one({'_id': ObjectId(user_id)})
    return result

# 根据用户姓名，在数据库查找用户
def find_by_username(username):
    return user_collection.find_one({'username': username})

# 验证密码
def verify_password(hashed_password, plain_password):
    return check_password_hash(hashed_password, plain_password)


