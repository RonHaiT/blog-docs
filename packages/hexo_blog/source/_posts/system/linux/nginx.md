---
title: Nginx安装配置
categories:
  - System
tags:
  - Linux
index_img: /img/cover/nginx.png
abbrlink: f317c24
date: 2019-05-10 10:32:05
---

## nginx 下载

nginx[官网地址](https://nginx.org/)

下载步骤

1.官网找到最新版

![image-20220622164438123](https://img.pythl.com/doc/image-20220622164438123.png)

2.复制下载链接地址

![image-20220622164438123](https://img.pythl.com/doc/image-20220622163536381.png)

3.下载`ngxin`

```bash
[root@localhost ~]# wget https://nginx.org/download/nginx-1.23.0.tar.gz -P /usr/src/
```

## nginx 安装

建议使用源码安装，或者官方的 rpm 包

1.解压下载的包文件

```bash
[root@localhost src]# tar xf nginx-1.23.0.tar.gz
```

2.进入解压文件中，并查看目录结构

```bash
[root@localhost src]# cd nginx-1.23.0
```

![image-20220622170200104](https://img.pythl.com/doc/image-20220622170200104.png)

红色框的颜色代表可执行，跟 windows 的 exe 文件同理

查看帮助命令

```bash
[root@localhost nginx-1.23.0]# ./configure --help
```

![image-20220622170306679](https://img.pythl.com/doc/image-20220622170306679.png)

3.安装编译环境

```bash
[root@localhost nginx-1.23.0]# yum -y install gcc pcre-devel zlib zlib-devel
```

4.执行环境检测

```bash
[root@localhost nginx-1.23.0]# ./configure --prefix=/usr/local/nginx
```

```bash
Configuration summary
  + using system PCRE library
  + OpenSSL library is not used
  + using system zlib library

  nginx path prefix: "/usr/local/nginx"
  nginx binary file: "/usr/local/nginx/sbin/nginx"
  nginx modules path: "/usr/local/nginx/modules"
  nginx configuration prefix: "/usr/local/nginx/conf"
  nginx configuration file: "/usr/local/nginx/conf/nginx.conf"
  nginx pid file: "/usr/local/nginx/logs/nginx.pid"
  nginx error log file: "/usr/local/nginx/logs/error.log"
  nginx http access log file: "/usr/local/nginx/logs/access.log"
  nginx http client request body temporary files: "client_body_temp"
  nginx http proxy temporary files: "proxy_temp"
  nginx http fastcgi temporary files: "fastcgi_temp"
  nginx http uwsgi temporary files: "uwsgi_temp"
  nginx http scgi temporary files: "scgi_temp"
```

4.编译

```bash
[root@localhost nginx-1.23.0]# make
```

5.安装

```bash
[root@localhost nginx-1.23.0]# make install
```

总结：

- 源码安装三步曲

  - 配置-编译-安装

- 配置 configure

  --prefix=path 安装路径

  --help 配置参数

- 编译

  make

- 安装

  make install

## nginx 启动

命令：`/usr/local/nginx/sbin/nginx`

查询端口是否被占用

```bash
#第一种
[root@localhost nginx]# lsof -i :80
#第二种
[root@localhost nginx]# netstat -ntpl
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN      1053/sshd
tcp        0      0 127.0.0.1:25            0.0.0.0:*               LISTEN      1303/master
tcp6       0      0 :::22                   :::*                    LISTEN      1053/sshd
tcp6       0      0 ::1:25                  :::*                    LISTEN      1303/master
```

启动 nginx 后查看

![image-20220622173058023](https://img.pythl.com/doc/image-20220622173058023.png)

## 访问 nginx

```bash
[root@localhost nginx]# elinks http://127.0.0.1 --dump
                               Welcome to nginx!

   If you see this page, the nginx web server is successfully installed and
   working. Further configuration is required.

   For online documentation and support please refer to [1]nginx.org.
   Commercial support is available at [2]nginx.com.

   Thank you for using nginx.

References
   Visible links
   1. http://nginx.org/
   2. http://nginx.com/
```

## 配置文件

```bash

#启动子进程程序默认用户
#user  nobody;
#一个主进程和多个工作进程。工作进程是单进程的，且不需要特殊授权即可运行；这里定义的是工作进程数量
worker_processes  1;

#全局错误日志的位置及日志格式
#error_log  logs/error.log;
#error_log  logs/error.log  notice;
#error_log  logs/error.log  info;

#pid        logs/nginx.pid;


events {
    #每个工作进程最大的并发数
    worker_connections  1024;
}


#http服务器设置
http {
    #设定mime类型，类型由mime.type文件定义
    include       mime.types;

    #
    default_type  application/octet-stream;

    #日志格式
    #log_format  main  '$remote_addr - $remote_user [$time_local] "$request" '
    #                  '$status $body_bytes_sent "$http_referer" '
    #                  '"$http_user_agent" "$http_x_forwarded_for"';
    #$remote_addr与$http_x_forwarded_for用以记录客户端的ip地址；
    #$remote_user：用来记录客户端用户名称；
    #$time_local： 用来记录访问时间与时区；
    #$request： 用来记录请求的url与http协议；
    #$status： 用来记录请求状态；成功是200，
    #$body_bytes_sent ：记录发送给客户端文件主体内容大小；
    #$http_referer：用来记录从那个页面链接访问过来的；
    #$http_user_agent：记录客户浏览器的相关信息；

    #全局访问日志路径
    #access_log  logs/access.log  main;
    #sendfile指令指定 nginx 是否调用sendfile 函数（zero copy 方式）来输出文件，对于普通应用，必须设为on。如果用来进行下载等应用磁盘IO重负载应用，可设置为off，以平衡磁盘与网络IO处理速度，降低系统uptime。
    sendfile        on;

    #此选项允许或禁止使用socke的TCP_CORK的选项，此选项仅在使用sendfile的时候使用
    #tcp_nopush     on;

    #长连接超时时间
    #keepalive_timeout  0;
    keepalive_timeout  65;

    #开启压缩
    #gzip  on;

    #配置虚拟主机
    server {
        #虚拟主机使用的端口
        listen       80;
        #虚拟主机域名
        server_name  localhost;

        #虚拟主机支持的字符集
        #charset koi8-r;

        #虚拟主机的访问日志路径
        #access_log  logs/host.access.log  main;

        #定义web根路径
        location / {
            #根目录路径
            root   html;
            #索引页
            index  index.html index.htm;
        }

        #error_page  404              /404.html;

        # redirect server error pages to the static page /50x.html
        #

        #根据错误码 返回对应的页面
        error_page   500 502 503 504  /50x.html;

        #定义页面路径
        location = /50x.html {
            root   html;
        }

        #定义反向代理服务器 数据服务器是lamp模型
        # proxy the PHP scripts to Apache listening on 127.0.0.1:80
        #
        #location ~ \.php$ {
        #    proxy_pass   http://127.0.0.1;
        #}


        #定义PHP为本机服务的模型
        # pass the PHP scripts to FastCGI server listening on 127.0.0.1:9000
        #
        #location ~ \.php$ {
        #    root           html;
        #    fastcgi_pass   127.0.0.1:9000;
        #    fastcgi_index  index.php;
        #    fastcgi_param  SCRIPT_FILENAME  /scripts$fastcgi_script_name;
        #    include        fastcgi_params;
        #}

        # deny access to .htaccess files, if Apache's document root
        # concurs with nginx's one
        #
        #拒绝apache DR目录及子目录下的.htaccess文件访问
        #location ~ /\.ht {
        #    deny  all;
        #}
    }


    # another virtual host using mix of IP-, name-, and port-based configuration
    #
    #server {
    #    listen       8000;
    #    listen       somename:8080;
    #    server_name  somename  alias  another.alias;

    #    location / {
    #        root   html;
    #        index  index.html index.htm;
    #    }
    #}


    #https的配置方案
    # HTTPS server
    #
    #server {
    #    listen       443 ssl;
    #    server_name  localhost;

    #    ssl_certificate      cert.pem;
    #    ssl_certificate_key  cert.key;

    #    ssl_session_cache    shared:SSL:1m;
    #    ssl_session_timeout  5m;

    #    ssl_ciphers  HIGH:!aNULL:!MD5;
    #    ssl_prefer_server_ciphers  on;

    #    location / {
    #        root   html;
    #        index  index.html index.htm;
    #    }
    #}

}

```
