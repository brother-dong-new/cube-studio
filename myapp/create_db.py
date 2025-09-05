#!/usr/bin/env python
import os,time
import pysnooper

# @pysnooper.snoop()
def init_db():
    SQLALCHEMY_DATABASE_URI = os.getenv('MYSQL_SERVICE', '')
    if SQLALCHEMY_DATABASE_URI:
        import sqlalchemy.engine.url as url
        uri = url.make_url(SQLALCHEMY_DATABASE_URI)
        """Inits the Myapp application"""
        
        # 检查是否是SQLite数据库
        if uri.drivername == 'sqlite':
            # SQLite数据库，确保目录存在
            db_path = uri.database
            # 确保路径是绝对路径
            if not os.path.isabs(db_path):
                db_path = os.path.abspath(db_path)
            db_dir = os.path.dirname(db_path)
            if db_dir and not os.path.exists(db_dir):
                os.makedirs(db_dir, exist_ok=True)
            print(f"SQLite database will be created at: {db_path}")
        else:
            # MySQL数据库
            import pymysql
            # 创建连接
            conn = pymysql.connect(host=uri.host, port=uri.port, user=uri.username, password=uri.password, charset='utf8mb4')
            # 创建游标
            cursor = conn.cursor()

            # 创建数据库的sql(如果数据库存在就不创建，防止异常)
            sql = "CREATE DATABASE IF NOT EXISTS %s DEFAULT   CHARACTER SET utf8 DEFAULT COLLATE utf8_general_ci;" % uri.database
            print(sql)
            # 执行创建数据库的sql
            cursor.execute(sql)
            conn.commit()


init_db()
