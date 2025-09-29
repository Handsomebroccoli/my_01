from pymongo import MongoClient
from config import Config
# 实例化数据库对象
client = MongoClient(Config.MONGODB_URI)
# 选择数据库，传入数据库名称的配置参数
db = client[Config.DATABASE_NAME]
# 选择集合，传入集合名字的配置参数
to_do_collection = db[Config.LIST_COLLECTION]
user_collection = db[Config.USER_COLLECTION]


