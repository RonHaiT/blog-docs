<<<<<<< HEAD
# 安装和访问

## Win安装`Mysql`

### 下载安装包

- [下载地址](https://downloads.mysql.com/archives/community/)

### 配置`Mysql`

- 解压到任意文件夹

- 在`MySQL`的安装目录下创建 `my.ini` 的文件，作为`MySQL`的配置文件。配置如下

  ```mysql
  [mysqld]
  
  port=3306
  
  basedir=C:\\Program Files\\mysql-5.7.31-winx64
  
  datadir=C:\\Program Files\\mysql-5.7.31-winx64\\data
  ```

- 查看配置文件优先级命令

  ```bash
  "C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe" --help --verbose
  # Default options are read from the following files in the given order:
  # C:\WINDOWS\my.ini C:\WINDOWS\my.cnf C:\my.ini C:\my.cnf C:\Program Files\mysql-5.7.31-winx64\my.ini C:\Program Files\mysql-5.7.31-winx64\my.cnf
  ```

- 初始化

  ```bash
  "C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe" --initialize-insecure
  ```

  初始化命令在执行时，会自动读取配置文件并执行初始化，此过程主要会做两件事：

  - 自动创建data目录，以后我们的数据都会存放在这个目录。
  - 同时创建建必备一些的数据，例如默认账户 root （无密码），用于登录`MySQL`并通过指令操作`MySQL`。

- 添加环境变量

  `"C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe"`添加到系统环境变量，后续至需要输入命令`mysqld`即可，前面的路径可以省略

> 强烈，建议大家还是把配置文件放在`MySQL`安装目录下，这样以后电脑上想要安装多个版本的`MySQL`时，配置文件可以相互独立不影响。
>
> 注意：如果你电脑的上述其他目录存在`MySQL`配置文件，建议删除，否则可能会影响`MySQL`的启动。

### 启动`Mysql`

- 临时启动

  ```bash
  "C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe"
  ```

  注意：此时程序会挂起，内部就是可以接收客户端发来的MySQL指令，关闭窗口或Ctrl+c 就可以停止运行。

  这种启动方式每次开机或想要开启都需要手动执行一遍命令比较麻烦。

- 制作windows服务，基于windows服务管理。

  ```ba
  "C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe" --install mysql57
  ```

  创建好服务之后，可以通过命令 启动和关闭服务，例如：

  ```bash
  net start mysql57
  
  net stop mysql57
  ```

  以后不再想要使用window服务了，也可以将制作的这个`MySQL`服务删除。

  ```bash
  "C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe" --remove mysql57
  ```

  

## Mac安装`Mysql`

### 下载安装包

官方下载地址：[`MySQL`](https://www.mysql.com/)

如何在官方地址找到适合自己的下载源：

- 首页找到`DOWNLOADS`

- 下载页找到`MySQL Community (GPL) Downloads »`，这个就是开源免费的版本

  `MySQL Enterprise Edition` 、`MySQL Cluster CGE`是收费版本不选

- `MySQL Community Downloads`页面找到`Download Archives`=>`MySQL Community Server`找到对应版本选择dmg下载即可

  `MySQL Community Downloads`页面找到`MySQL Community Server`可以直接下载最新的mysql版本一般为`8.xx`

- 一般下载5.3几版本，我用的5.3.1

### 安装mysql

- 打开`mysql-5.7.31-macos10.14-x86_64.dmg`

- 继续安装->同意许可=>输入密码或者录入指纹授权安装


### 配置Mysql

- 查看安装的mysql目录

  - 通过访达的前往文件夹查看=>输入`/usr/local/`

    <center>
      <img src="https://img.pythl.com/image-20211229002419569.png" alt="image-20211228232255870" style="width:300px" />
      <img src="https://img.pythl.com/image-20211228232559175.png"  alt="image-20211228232559175" style="width:500px"/>
    </center>

  - 通过命令行查看：`cd /usr/local/mysql` `ls -la`查看目录详情

- 设置环境变量

  1. 编辑`~/.zshrc`或者`~/.zprofile`

  2. 我是编辑的`~/.zshrc`，了解了下目前的mac都是用此配置文件，增加以下内容

     `vim ~/.zshrc`以下是我的配置文件

     ```bash
     source ~/.bash_profile
     export ANDROID_HOME=$HOME/Library/Android/sdk
     export PATH=$PATH:$ANDROID_HOME/emulator
     export PATH=$PATH:$ANDROID_HOME/tools
     export PATH=$PATH:$ANDROID_HOME/tools/bin
     export PATH=$PATH:$ANDROID_HOME/platform-tools
     
     #flutter环境变量
     export PATH=/Users/thell/flutter/bin:$PATH
     
     #mysql环境配置
     export PATH=$PATH:/usr/local/mysql/bin
     export PATH=$PATH:/usr/local/mysql
     export PATH=$PATH:/usr/local/mysql/support-files
     
     "~/.zshrc" 14L, 445B
     ```

  3. 让配置文件生效`source ~/.zshrc`,就可以使用`mysql` `mysqld`加命令，不用带`/usr/local/mysql`前缀

- 设置配置文件：新建`/usr/local/mysql/etc/my.cnf`，增加以下内容：

  ```mysql
  [mysqld]
  
  port=3306
  
  basedir=/usr/local/mysql
  
  datadir=/usr/local/mysql/data
  ```

- 启动mysql服务报错处理：

  ```bash
  $ mysql.server start
  Starting MySQL
  . ERROR! The server quit without updating PID file (/usr/local/mysql/data/jh.local.pid).
  $ mysql.server status
  /usr/local/mysql/support-files/mysql.server: line 365: pidof: command not found
   ERROR! MySQL is not running
  ```

- ```bash
  Starting MySQL
   SUCCESS!
  thell@hailongdeMacBook-Air mysql % /usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
  cat: /usr/local/mysql/data/hailongdeMacBook-Air.local.pid: Permission denied
  rm: /tmp/mysql.sock: Permission denied
  /usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
  /usr/local/mysql/bin/mysqld_safe: line 198: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
  /usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
  ```

- 因为mac系统启动自动启动了mysql,查看是否启动了mysql命令：`ps -ef | grep mysql`

  <img src="assets/image-20211228234435404.png"/>

- 查案启动文件是否存在：`cd /Library/LaunchDaemons` `ls`可查看到`com.oracle.oss.mysql.mysqld.plist`

  <img src="assets/image-20211228234704493.png"/>

- 卸载系统自动启动：`sudo launchctl unload -w /Library/LaunchDaemons/com.oracle.oss.mysql.mysqld.plist`

  - 详细说明参考：[MySQL 启动报错问题排查 - 知乎 (zhihu.com)](https://zhuanlan.zhihu.com/p/25182827)

- 删除mysql的进程：`ps -ef | grep mysql`找到相应的进程id，`kill -9 id号`全部删除掉

- `mysql`目录下的`data`下的日志文件要有读写权限`sudo chmod -R a+rwx /usr/local/mysql/data/hailongdeMacBook-Air.local.err`

```bash
Starting MySQL
./usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
/usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
/usr/local/mysql/bin/mysqld_safe: line 198: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
/usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
 ERROR! The server quit without updating PID file (/usr/local/mysql/data/hailongdeMacBook-Air.local.pid).
```

- `mysql`目录下的`data`用户组的是`mysql`不能为`_mysql`,执行命令:`sudo chown -R mysql:mysql  /usr/local/mysql/data/*`

```bash
thell@hailongdeMacBook-Air LaunchDaemons % mysql.server start
Starting MySQL
.. ERROR! The server quit without updating PID file (/usr/local/mysql/data/hailongdeMacBook-Air.local.pid)
```

- 以上全部更改后,执行`sudo mysql.server start`,启动成功，不用sudo会提示权限不够


## 连接`Mysql`

- 命令

  连接远程数据库

  ```bash
  mysql -h 42.192.55.206 -u blog -p
  ```

  连接本地数据库

  ```mysql
  mysql -uroot -p
  ```

=======
# 安装和访问

## Win安装`Mysql`

### 下载安装包

- [下载地址](https://downloads.mysql.com/archives/community/)

### 配置`Mysql`

- 解压到任意文件夹

- 在`MySQL`的安装目录下创建 `my.ini` 的文件，作为`MySQL`的配置文件。配置如下

  ```mysql
  [mysqld]
  
  port=3306
  
  basedir=C:\\Program Files\\mysql-5.7.31-winx64
  
  datadir=C:\\Program Files\\mysql-5.7.31-winx64\\data
  ```

- 查看配置文件优先级命令

  ```bash
  "C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe" --help --verbose
  # Default options are read from the following files in the given order:
  # C:\WINDOWS\my.ini C:\WINDOWS\my.cnf C:\my.ini C:\my.cnf C:\Program Files\mysql-5.7.31-winx64\my.ini C:\Program Files\mysql-5.7.31-winx64\my.cnf
  ```

- 初始化

  ```bash
  "C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe" --initialize-insecure
  ```

  初始化命令在执行时，会自动读取配置文件并执行初始化，此过程主要会做两件事：

  - 自动创建data目录，以后我们的数据都会存放在这个目录。
  - 同时创建建必备一些的数据，例如默认账户 root （无密码），用于登录`MySQL`并通过指令操作`MySQL`。

- 添加环境变量

  `"C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe"`添加到系统环境变量，后续至需要输入命令`mysqld`即可，前面的路径可以省略

> 强烈，建议大家还是把配置文件放在`MySQL`安装目录下，这样以后电脑上想要安装多个版本的`MySQL`时，配置文件可以相互独立不影响。
>
> 注意：如果你电脑的上述其他目录存在`MySQL`配置文件，建议删除，否则可能会影响`MySQL`的启动。

### 启动`Mysql`

- 临时启动

  ```bash
  "C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe"
  ```

  注意：此时程序会挂起，内部就是可以接收客户端发来的MySQL指令，关闭窗口或Ctrl+c 就可以停止运行。

  这种启动方式每次开机或想要开启都需要手动执行一遍命令比较麻烦。

- 制作windows服务，基于windows服务管理。

  ```ba
  "C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe" --install mysql57
  ```

  创建好服务之后，可以通过命令 启动和关闭服务，例如：

  ```bash
  net start mysql57
  
  net stop mysql57
  ```

  以后不再想要使用window服务了，也可以将制作的这个`MySQL`服务删除。

  ```bash
  "C:\Program Files\mysql-5.7.31-winx64\bin\mysqld.exe" --remove mysql57
  ```

  

## Mac安装`Mysql`

### 下载安装包

官方下载地址：[`MySQL`](https://www.mysql.com/)

如何在官方地址找到适合自己的下载源：

- 首页找到`DOWNLOADS`

- 下载页找到`MySQL Community (GPL) Downloads »`，这个就是开源免费的版本

  `MySQL Enterprise Edition` 、`MySQL Cluster CGE`是收费版本不选

- `MySQL Community Downloads`页面找到`Download Archives`=>`MySQL Community Server`找到对应版本选择dmg下载即可

  `MySQL Community Downloads`页面找到`MySQL Community Server`可以直接下载最新的mysql版本一般为`8.xx`

- 一般下载5.3几版本，我用的5.3.1

<img src="assets/image-20211228224413900.png"/>

### 安装mysql

- 打开`mysql-5.7.31-macos10.14-x86_64.dmg`

  <img src="assets/image-20211228231804704.png"/>

- 继续安装->同意许可=>输入密码或者录入指纹授权安装

  <img src="assets/image-20211228231928208.png"/>

### 配置Mysql

- 查看安装的mysql目录

  - 通过访达的前往文件夹查看=>输入`/usr/local/`

    <center>
      <img src="https://img.pythl.com/image-20211229002419569.png" alt="image-20211228232255870" style="width:300px" />
      <img src="https://img.pythl.com/image-20211228232559175.png"  alt="image-20211228232559175" style="width:500px"/>
    </center>

  - 通过命令行查看：`cd /usr/local/mysql` `ls -la`查看目录详情

- 设置环境变量

  1. 编辑`~/.zshrc`或者`~/.zprofile`

  2. 我是编辑的`~/.zshrc`，了解了下目前的mac都是用此配置文件，增加以下内容

     `vim ~/.zshrc`以下是我的配置文件

     ```bash
     source ~/.bash_profile
     export ANDROID_HOME=$HOME/Library/Android/sdk
     export PATH=$PATH:$ANDROID_HOME/emulator
     export PATH=$PATH:$ANDROID_HOME/tools
     export PATH=$PATH:$ANDROID_HOME/tools/bin
     export PATH=$PATH:$ANDROID_HOME/platform-tools
     
     #flutter环境变量
     export PATH=/Users/thell/flutter/bin:$PATH
     
     #mysql环境配置
     export PATH=$PATH:/usr/local/mysql/bin
     export PATH=$PATH:/usr/local/mysql
     export PATH=$PATH:/usr/local/mysql/support-files
     
     "~/.zshrc" 14L, 445B
     ```

  3. 让配置文件生效`source ~/.zshrc`,就可以使用`mysql` `mysqld`加命令，不用带`/usr/local/mysql`前缀

- 设置配置文件：新建`/usr/local/mysql/etc/my.cnf`，增加以下内容：

  ```mysql
  [mysqld]
  
  port=3306
  
  basedir=/usr/local/mysql
  
  datadir=/usr/local/mysql/data
  ```

- 启动mysql服务报错处理：

  ```bash
  $ mysql.server start
  Starting MySQL
  . ERROR! The server quit without updating PID file (/usr/local/mysql/data/jh.local.pid).
  $ mysql.server status
  /usr/local/mysql/support-files/mysql.server: line 365: pidof: command not found
   ERROR! MySQL is not running
  ```

- ```bash
  Starting MySQL
   SUCCESS!
  thell@hailongdeMacBook-Air mysql % /usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
  cat: /usr/local/mysql/data/hailongdeMacBook-Air.local.pid: Permission denied
  rm: /tmp/mysql.sock: Permission denied
  /usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
  /usr/local/mysql/bin/mysqld_safe: line 198: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
  /usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
  ```

- 因为mac系统启动自动启动了mysql,查看是否启动了mysql命令：`ps -ef | grep mysql`

  <img src="assets/image-20211228234435404.png"/>

- 查案启动文件是否存在：`cd /Library/LaunchDaemons` `ls`可查看到`com.oracle.oss.mysql.mysqld.plist`

  <img src="assets/image-20211228234704493.png"/>

- 卸载系统自动启动：`sudo launchctl unload -w /Library/LaunchDaemons/com.oracle.oss.mysql.mysqld.plist`

  - 详细说明参考：[MySQL 启动报错问题排查 - 知乎 (zhihu.com)](https://zhuanlan.zhihu.com/p/25182827)

- 删除mysql的进程：`ps -ef | grep mysql`找到相应的进程id，`kill -9 id号`全部删除掉

- `mysql`目录下的`data`下的日志文件要有读写权限`sudo chmod -R a+rwx /usr/local/mysql/data/hailongdeMacBook-Air.local.err`

```bash
Starting MySQL
./usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
/usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
/usr/local/mysql/bin/mysqld_safe: line 198: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
/usr/local/mysql/bin/mysqld_safe: line 144: /usr/local/mysql/data/hailongdeMacBook-Air.local.err: Permission denied
 ERROR! The server quit without updating PID file (/usr/local/mysql/data/hailongdeMacBook-Air.local.pid).
```

- `mysql`目录下的`data`用户组的是`mysql`不能为`_mysql`,执行命令:`sudo chown -R mysql:mysql  /usr/local/mysql/data/*`

```bash
thell@hailongdeMacBook-Air LaunchDaemons % mysql.server start
Starting MySQL
.. ERROR! The server quit without updating PID file (/usr/local/mysql/data/hailongdeMacBook-Air.local.pid)
```

- 以上全部更改后,执行`sudo mysql.server start`,启动成功，不用sudo会提示权限不够

  <img src="assets/image-20211229001017702.png" />

## 连接`Mysql`

- 命令

  连接远程数据库

  ```bash
  mysql -h 42.192.55.206 -u blog -p
  ```

  连接本地数据库

  ```mysql
  mysql -uroot -p
  ```
### 本地无法连接服务器Mysql

登录服务器

```bash
mysql -u root -p
#输入密码登录
use mysql;
select host from user where user='root';
select host from user where user='blog';
```

![image-20221106200234484](https://img.pythl.com/doc/image-20221106200234484.png)

确定远程是无法连接mysql,默认mysql是本地连接

### 开启远程连接数据库

### 查询远程连接权限

```bash
mysql> select host from user where user ='root';
+---------------+
| host          |
+---------------+
| 127.0.0.1     |
| ::1           |
| localhost     |
| vm-0-6-centos |
+---------------+
4 rows in set (0.00 sec)

mysql> select host from user where user ='blog';
+-----------+
| host      |
+-----------+
| 127.0.0.1 |
| localhost |
+-----------+
2 rows in set (0.00 sec)
```

在MySql本机连接mysql。

```bash
use mysql        #打开mysql数据库

#将host设置为%表示任何ip都能连接mysql，当然您也可以将host指定为某个ip

update user set host='%' where user='root';

flush privileges;    #刷新权限表，使配置生效
```

然后我们就能远程连接我们的mysql了。

### 关闭远程连接

如果您想关闭远程连接，恢复mysql的默认设置(只能本地连接)，您可以通过以下步骤操作：

```bash
use mysql        #打开mysql数据库

#将host设置为localhost表示只能本地连接mysql

update user set host='localhost' where user='root';

flush privileges;    #刷新权限表，使配置生效
```

## 添加用户远程连接

### 查询所有用户的权限

```bash
mysql> select user,host from mysql.user;
+---------+---------------+
| user    | host          |
+---------+---------------+
| longhai | %             |
| blog    | 127.0.0.1     |
| root    | 127.0.0.1     |
| root    | ::1           |
| blog    | localhost     |
| longhai | localhost     |
| root    | localhost     |
| root    | vm-0-6-centos |
+---------+---------------+
8 rows in set (0.00 sec)


mysql>  SELECT DISTINCT CONCAT('User: ''',user,'''@''',host,''';') AS query FROM mysql.user;
+-------------------------------+
| query                         |
+-------------------------------+
| User: 'longhai'@'%';          |
| User: 'blog'@'127.0.0.1';     |
| User: 'root'@'127.0.0.1';     |
| User: 'root'@'::1';           |
| User: 'blog'@'localhost';     |
| User: 'longhai'@'localhost';  |
| User: 'root'@'localhost';     |
| User: 'root'@'vm-0-6-centos'; |
+-------------------------------+
8 rows in set (0.00 sec)
```

### 添加用户授权

添加一个用户名为hailong，密码为123456，权限为%(表示任意ip都能连接)的远程连接用户。命令参考如下：

```bash
#授权访问所有数据库示例:
grant all on *.* to '用户名'@'%' identified by '密码';
flush privileges;
#授权指定数据库示例:
mysql> mysql> grant all privileges on 数据库名.* to '用户名'@'%' IDENTIFIED  by '密码';
flush privileges;
```

mysql8.0不支持以上语法

```bash
create USER '用户名'@'%' IDENTIFIED BY '密码';
# 将要修改的用户权限改为%
update user set host = '%' where user ='root';
# 刷新权限
flush privileges;
```

### 删除用户权限 

```bash
mysql>  SELECT DISTINCT CONCAT('User: ''',user,'''@''',host,''';') AS query FROM mysql.user;
+-------------------------------+
| query                         |
+-------------------------------+
| User: 'longhai'@'%';          |
| User: 'blog'@'127.0.0.1';     |
| User: 'root'@'127.0.0.1';     |
| User: 'root'@'::1';           |
| User: 'blog'@'localhost';     |
| User: 'longhai'@'localhost';  |
| User: 'root'@'localhost';     |
| User: 'root'@'vm-0-6-centos'; |
+-------------------------------+
8 rows in set (0.00 sec)

mysql> delete from user where user='longhai' and host='localhost';
Query OK, 1 row affected (0.01 sec)

mysql>  SELECT DISTINCT CONCAT('User: ''',user,'''@''',host,''';') AS query FROM mysql.user;
+-------------------------------+
| query                         |
+-------------------------------+
| User: 'longhai'@'%';          |
| User: 'blog'@'127.0.0.1';     |
| User: 'root'@'127.0.0.1';     |
| User: 'root'@'::1';           |
| User: 'blog'@'localhost';     |
| User: 'root'@'localhost';     |
| User: 'root'@'vm-0-6-centos'; |
+-------------------------------+
7 rows in set (0.00 sec)

mysql> delete from user where user='longhai' and host='%';
Query OK, 1 row affected (0.00 sec)
```



## mac开机自动启动

1.编辑一个启动文件

```bash
sudo vim /Library/LaunchDaemons/com.mysql.plist
```

2.输入启动命令

```bash
<?xml version="1.0" encoding="UTF-8"?>    
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">    
<plist version="1.0">    
  <dict>    
    <key>KeepAlive</key>    
    <true/>    
    <key>Label</key>    
    <string>com.mysql.mysqld</string>    
    <key>ProgramArguments</key>    
    <array>    
    <string>/usr/local/mysql/bin/mysqld_safe</string>    
    <string>--user=root</string>    
    </array>      
  </dict>    
</plist>
```

3.加载文件

```bash
sudo launchctl load -w /Library/LaunchDaemons/com.mysql.plist 
```

查看是否启动

```bash
ps -ef | grep mysql
```

