---
title: UWSGI安装使用
categories:
  - Python
tags:
  - Linux
index_img: /img/cover/nginx.png
abbrlink: 944f3138
date: 2019-04-29 10:32:05
---

## 安装

```bash
[root@pythl_51 ~]# pip3 install -i https://pypi.tuna.tsinghua.edu.cn/simple/ uwsgi
```

## 编写配置文件

`touch uwsgi.ini ` #手动创建此`uwsgi`的配置文件，写入如下的内容参数，去启动项目

`vim uwsgi.ini`,添加如下配置信息

```bash
[uwsgi]
# Django-related settings
# the base directory (full path)
#  填写crm项目的第一层绝对路径
chdir           = /opt/mysite/
# Django's wsgi file
# 填写crm项目第二层的相对路径，找到第二层目录下的wsgi.py
# 这里填写的不是路径，是以上一个参数为相对，找到第二层项目目录下的wsgi.py文件
module          = mysite.wsgi
# the virtualenv (full path)
# 填写虚拟环境解释器的第一层工作目录
home            = /opt/venvs/mysite
# process-related settings
# master
master          = true
# maximum number of worker processes
# 代表定义uwsgi运行的多进程数量，官网给出的优化建议是 2*cpu核数+1 ，单核的cpu填写几?
# 如果是单进程，十万个请求，都丢给一个进程去处理
# 3个工作进程，十万个请求，就分给了3个进程去分摊处理
processes       = 3

# the socket (use the full path to be safe
# 这里的socket参数，是用于和nginx结合部署的unix-socket参数，这里临时先暂停使用
# socket          = 0.0.0.0:8000
#  线上不会用http参数，因为对后端是不安全的，使用socket参数是安全的连接，用nginx反向代理去访问
# 后端程序是运行在防火墙内部，外网是无法直接访问的
# 临时使用http参数，便于我们用浏览器调试访问
http =  0.0.0.0:9000

# ... with appropriate permissions - may be needed
# chmod-socket    = 664
# clear environment on exit
vacuum          = true
```

## 命令启动`uwsgi`

`uwsgi  --ini  ./uwsgi.ini  #指定配置文件启动后端`

启动前确定虚拟环境的 pip 依赖都已全部安装

```bash
[root@pythl_51 opt]# uwsgi --ini ./uwsgi.ini
[uWSGI] getting INI configuration from ./uwsgi.ini
*** Starting uWSGI 2.0.20 (64bit) on [Sat Jun 25 05:13:28 2022] ***
compiled with version: 4.8.5 20150623 (Red Hat 4.8.5-44) on 25 June 2022 08:45:55
os: Linux-3.10.0-1160.el7.x86_64 #1 SMP Mon Oct 19 16:18:59 UTC 2020
nodename: pythl_51
machine: x86_64
...
spawned uWSGI master process (pid: 2221)
spawned uWSGI worker 1 (pid: 2222, cores: 1)
spawned uWSGI worker 2 (pid: 2223, cores: 1)
spawned uWSGI worker 3 (pid: 2224, cores: 1)
spawned uWSGI http 1 (pid: 2225)
```

```bash
(mysite) [root@pythl_51 mysite]# cat /opt/uwsgi.ini
[uwsgi]
chdir = /opt/mysite/
module = mysite.wsgi
home = /opt/venvs/mysite
master = true
disable-loggin = false
processes = 3
http = 0.0.0.0:9000
vacuum = true
```

## 常见报错

### pip 依赖未安装

![image-20220627112412621](https://img.pythl.com/doc/image-20220627112412621.png)
