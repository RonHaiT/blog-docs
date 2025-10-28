# 糖谷crm系统

## 初始化项目

### 创建项目

打开 pycharm,新建 python 项目,取名 tanggu_crm,选择创建虚拟环境

![image-20231104105615322](../../assets/image-20231104105615322.png)

完成后的效果图如下:

![image-20231104105708385](../../assets/image-20231104105708385.png)

安装 django

```bash
pip3 install django==3.2
```

查看安装的项目

```bash
pip3 list
```

![image-20231104105854537](../../assets/image-20231104105854537.png)

创建项目

```bash
tangu_crm django-admin startproject crm .
```

![image-20231104105954282](../../assets/image-20231104105954282.png)

创建两个 app

```bash
django-admin startapp web
django-admin startapp rbac
```

![image-20231104110028046](../../assets/image-20231104110028046.png)

- rbac权限组件

  权限组件,权限相关的表放在此 app 的 models.py文件中

- web 销售管理系统

  销售管理系统,销售管理系统的表放在此 app 的 models.py文件中

### pycharm快速启动

找到 pycharm 的Configurations

![image-20231104194655314](../../assets/image-20231104194655314.png)

点击出现如下所示

![image-20231104194758010](../../assets/image-20231104194758010.png)

选择 django-server

![image-20231104195115276](../../assets/image-20231104195115276.png)

输入项目启动名称选择,点击fix 配置项目

![image-20231104195228206](../../assets/image-20231104195228206.png)

![image-20231104195348016](../../assets/image-20231104195348016.png)

配置完成点击启动按钮可以自动启动项目

![image-20231104195434449](../../assets/image-20231104195434449.png)

输入启动地址或 ctrl+启动界面的 ip 地址可以访问项目

![image-20231104195526282](../../assets/image-20231104195526282.png)

### 配置项目中文和时区

找到项目 settings.py

```python
#LANGUAGE_CODE = 'en-us'
#TIME_ZONE = 'UTC'
# 改为以下设置:
LANGUAGE_CODE = 'zh-hans'

TIME_ZONE = 'Asia/Shanghai'
```

## 录入权限信息

### 注册app 及生成数据表

注册 app,配置了 pycharm 的快速启动,注册会有提示信息

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'web.apps.WebConfig',
    'rbac.apps.RbacConfig'
]
```

### 录入模型数据

`rbac/models.py`

```python
from django.db import models


class Permission(models.Model):
    """
    权限表
    """
    title = models.CharField(verbose_name='标题', max_length=32)
    url = models.CharField(verbose_name='含正则的URL', max_length=128)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = '权限'  # 单数形式的显示名称
        verbose_name_plural = '权限列表'  # 复数形式的显示名称


class Role(models.Model):
    """
    角色
    """
    title = models.CharField(verbose_name='角色名称', max_length=32)
    permissions = models.ManyToManyField(verbose_name='拥有的所有权限', to='Permission', blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = '角色'  # 单数形式的显示名称
        verbose_name_plural = '角色列表'  # 复数形式的显示名称


class UserInfo(models.Model):
    """
    用户表
    """
    name = models.CharField(verbose_name='用户名', max_length=32)
    password = models.CharField(verbose_name='密码', max_length=64)
    email = models.CharField(verbose_name='邮箱', max_length=32)
    roles = models.ManyToManyField(verbose_name='拥有的所有角色', to='Role', blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '用户'  # 单数形式的显示名称
        verbose_name_plural = '用户列表'  # 复数形式的显示名称
```

`web/models.py`

```python
from django.db import models


class Customer(models.Model):
    """
    客户表
    """
    name = models.CharField(verbose_name='姓名', max_length=32)
    age = models.CharField(verbose_name='年龄', max_length=32)
    email = models.EmailField(verbose_name='邮箱', max_length=32)
    company = models.CharField(verbose_name='公司', max_length=32)


class Payment(models.Model):
    """
    付费记录
    """
    customer = models.ForeignKey(verbose_name='关联客户', to='Customer',on_delete=models.CASCADE)
    money = models.IntegerField(verbose_name='付费金额')
    create_time = models.DateTimeField(verbose_name='付费时间', auto_now_add=True)
```

生成数据库表

- 命令式

  ```bash
  # 指定那个 app 的模型
  python manage.py makemigrations web
  # 全部注册了的 app 模型
  python manage.py makemigrations 
  ```

- pycharm 快速方式

  ![image-20231104201142946](../../assets/image-20231104201142946.png)

  快捷键:mac:options+r win:ctrl+r

  命令行输入 m 即可提示生成和迁移命令

  ![image-20231104201335679](../../assets/image-20231104201335679.png)

### 创建超级管理员帐户

```bash
python manage.py createsuperuser
```

![image-20231104201656070](../../assets/image-20231104201656070.png)

### 注册模型配置名称

找到 rbac 下的 admin.py

```python
from django.contrib import admin

# Register your models here.
from . import models


admin.site.register(models.Permission)
admin.site.register(models.Role)
admin.site.register(models.UserInfo)
```

更改用户模型在后台的显示文字,模型类中增加

```python
class Permission(models.Model):
    """
    权限表
    """
    title = models.CharField(verbose_name='标题', max_length=32)
    url = models.CharField(verbose_name='含正则的URL', max_length=128)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = '权限'  # 单数形式的显示名称
        verbose_name_plural = '权限列表'  # 复数形式的显示名称
```

![image-20231104203548560](../../assets/image-20231104203548560.png)

更改 app 的后台显示名称,找到 app 下的 `apps.py`

```python
from django.apps import AppConfig

class RbacConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'rbac' # 指定您的应用程序名称
    verbose_name = '权限管理'  # 设置您希望显示的应用程序名称
```

![image-20231104204455252](../../assets/image-20231104204455252.png)

### 录入url 到数据库

在权限列表录入以下权限

- 客户管理
  - 客户列表：/customer/list/
  - 添加客户：/customer/add/
  - 删除客户：/customer/list/(?P<cid>\d+)/
  - 修改客户：/customer/edit/(?P<cid>\d+)/
  - 批量导入：/customer/import/
  - 下载模板：/customer/tpl/
- 账单管理
  - 账单列表：/payment/list/
  - 添加账单：/payment/add/
  - 删除账单：/payment/del/(?P<pid>\d+)/
  - 修改账单：/payment/edit/<?P<pid>\d+/

录入角色信息

- CEO
- 销售总监
- 财务总监

录入用户信息

- 红糖

  CEO

- 焦糖

  财务总监

- 白糖

  销售总监