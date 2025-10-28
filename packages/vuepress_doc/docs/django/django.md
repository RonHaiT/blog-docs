## 安装环境

1. 安装python3

2. 安装Django

   ```bash
   pip install django
   ```

## 创建运行项目

1. 创建Django项目

   `django-admin startproject xxxx`

2. 运行Django项目

   `python manage.py runserver 8080`

3. 修改支持中文

   ```python
   #LANGUAGE_CODE = 'en-us'
   LANGUAGE_CODE = 'zh-hans'
   #TIME_ZONE = 'UTC'
   TIME_ZONE = 'Asia/Shanghai'
   ```

## 创建Django应用

1. 命令行输入(在 project 文件夹下操作)

   `python manage.py startapp blog`

   在指定目录创建：

   - 在项目的settting下新建apps目录，在apps目录下建立需要新建app的目录

   - 执行创建命令

     ```bash
     python manage.py startapp app名 ./项目名/apps/app名
     ```

   - 在配置文件加入django查找路径配置

     ```python
     import sys
     import os
     sys.path.insert(0,os.path.join(BASE_DIR,'apps'))
     ```
     
     pycharm重置报错
     
     ![image-20221208132831653](https://img.pythl.com/doc/image-20221208132831653.png)

2. 注册应用

   `在 settings.py 中的 INSTALLED_APPS 列表中注册 'blog' 应用`

3. 修改默认数据库sqlite为mysql数据库

   - 安装mysqldb

     `pip install pymysql`

   - 在setting.py中的DATABASES列表，做以下修改：

     ```pyt
     'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
        }
     # ===>
     'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': 'blog_project_db',
            'USER': 'root',
            'PASSWORD': '123456',
            'HOST': 'localhost',
            'PORT': '3306',
        }
     ```

   - 会自动下载安装最新的 pymysql，然后在项目下的 init 文件中加入如下代码,让 django 支持 MySql 数据库

     ```python
     import pymysql
     pymysql.install_as_MySQLdb()
     ```

     

   ## mysql数据库导出
   
   ```bash
   #导出所有的数据库数据文件
   mysqldump -uroot -p --all-databases
   #导出数据库结构不包含数据
   mysqldump -uroot -d  > /opt/mysql.sql
   ```
   
   ## mysql数据库导入
   
   ```bash
   mysql -uroot -p < /opt/mysql.sql
   ```
   
   