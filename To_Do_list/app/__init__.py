from flask import Flask
from config import Config



def create_app():
    app = Flask(__name__)  # 实例化app应用

    app.config.from_object(Config)  # 加载配置
    from app.blueprints.main import main_bp   # 导入主蓝图
    from app.blueprints.errors import errors_bp  # 导入错蓝图
    from app.blueprints.user import user_bp   # 弄了一下午，忘记导入蓝图了
    app.register_blueprint(main_bp)  # 注册蓝图
    app.register_blueprint(errors_bp)  # 注册蓝图
    app.register_blueprint(user_bp) # 弄了一下午，忘记导入蓝图了
    return app   # 返回应用实例
