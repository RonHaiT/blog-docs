---
title: SSH远程管理
categories:
  - Linux
tags:
  - SSH
index_img: /img/cover/ssh.png
abbrlink: e8f6068c
date: 2019-05-29 10:32:05
---

## 禁止 root 用户登录

1 创建普通用户

```bash
[root@thell ~]# adduser thell
[root@thell ~]# passwd thell #输入2次密码
```

2.确保 wheel 组在 sudo 的权限配置文件/etc/sudoers 中已添加

3.执行下面语句添加分组

```bash
[root@thell ~]# gpasswd -a thell wheel
Adding user thell to group wheel
```

4.修改 sudoers 文件

默认 root 用户对该文件只有读权限，需要先添加权限再修改
命令

```bash
chmod +w /etc/sudoers
#增加权限如下图
vim /etc/sudoers
#记得把权限再改回来
chmod -w /etc/sudoers
```

![image-20221102141404252](https://img.pythl.com/doc/image-20221102141404252.png)

禁止 root 远程登录

```bash
vi /etc/ssh/sshd_config
```

找到`PermitRootLogin yes`这一行，将`yes`改为`no`，保存退出即可

进入`vim`后输入：`/PermitRootLogin`找到

重启`ssh`服务：`systemctl restart sshd`

### 重启

### `shutdown`

- `shutdown`命令可以**安全关闭**或者**重新启动系统**

| 选项 |   含义   |
| :--: | :------: |
|  -r  | 重新启动 |

> - **不指定选项和参数**，默认表示**1 分钟之后** **关闭电脑**
> - 远程维护服务器时，最好不要关闭系统，而应该重新启动系统

- 常用命令示例：

```bash
#重新启动操作系统，其中now表示现在
$ shutdouwn-r now

#立刻关机，其中now表示现在
$ shutdoun now

#系统在今天的20：25会关机
$ shutdowin 20：25

#系统再过十分钟后自动关机
$ shutdown +10

#取消之前指定的关机计划
$ shutdown-c
```

### 查看或配置网卡信息

### 视图模式更改网络

```bash
nmtui
```

### 查看 ip 地址

- `ifconfig`可以查看/配置计算机当前的网卡配置信息

```bash
#查看网卡配置信息
$ ifconfig

#查看网卡对应的IP地址
$ ifconfig I grep inet
```

> 提示：一台计算机中有可能会有一个物理网卡和多个虚拟网卡，在 Linux 中物理网卡的名字通常以`ensxx`表示

### 查看网卡状态

- 查看网卡命令，如果网卡是红色代表未激活

```bash
nmcli d
```

> `ifconfig not found` 需要激活网卡

### 激活网卡

```bash
`nmcli d connect ens33 #(网卡名)
```

### 配置网卡

```bash
vim /etc/sysconfig/network-scripts/ifcfg-ens33

#增加更改网卡设置
TYPE=Ethernet
PROXY_METHOD=none
BROWSER_ONLY=n
BOOTPROTO=static  #静态地址
IPADDR=192.168.52.129 #ip
GATEWAY=192.168.52.1 #网关
NETMASK=255.255.255.0 #子网
DNS1=192.168.52.1 #dns
DNS2=8.8.8.8
DEFROUTE=yesIPV4_FAILURE_FATAL=no
IPV6INIT=yes
IPV6_AUTOCONF=yes
IPV6_DEFROUTE=yes
IPV6_FAILURE_FATAL=no
NAME=ens33
UUID=641ac3c7-41db-4e6c-b713-559452772063
DEVICE=ens33
ONBOOT=yes #yes开机自动启动
```

### 重启网卡

```bash
nmcli c up ens160
nmcli d reapply ens160
nmcli d connect ens160
```

### 测试网络

- `ping`一般用于检测当前计算机到目标计算机之间的网络是否通畅，数值越大，速度越慢
  - `ping`的工作原理与潜水艇的声纳相似，ping 这个命令就是取自声纳的声音
  - 网络管理员之间也常将 ping 用作动词—`ping`**一下计算机 X**，看他是否开着

> 在 Linux 中，想要终止一个终端程序的执行，绝大多数都可以使用`CTRL+C`

## 远程登录或复制文件

### `SSH`基础

- **在 Linux 中 SSH 是非常常用的工具，通过 SSH 客户端 我们可以连接到运行了 SSH 服务器的远程机器上**

  - 数据传输是加密的，可以防止信息泄漏

  - 数据传输是压缩的，可以提高传输速度

- **SSH 客户端**是一种使用 Secure Shel1（SSH）协议连接到远程计算机的软件程序

- SSH 是目前较可靠，专为远程登录会话和其他网络服务提供安全性的协议

  - 利用 SSH 协议可以有效防止远程管理过程中的信息泄露
  - 通过 sSH 协议可以对所有传输的数据进行加密，也能够防止 DNS 欺骗和 IP 欺骗

- SSH 的另一项优点是传输的数据可以是经过压缩的，所以可以加快传输的速度

### `SSH`客户端的简单使用

```bash
ssh [-p port] user@remote
```

- `user`是在远程机器上的用户名，如果不指定的话默认为当前用户
- `remote`是远程机器的地址，可以是 IP/域名，或者是后面会提到的别名
- `port `是`SSH Server`监听的端口，如果不指定，就为默认值`22`

> 提示：
>
> - 使用 exit 退出当前用户的登录
>
> 注意：
>
> - `ssh`这个终端命令只能在 Linux 或者`UIX`系统下使用
> - 如果在`windows`系统中，可以安装`PuTTY`或者`XShell`客服端即可

### `Windows`下`SSH`客户端的安装

- `Putty`
- `XShell`

### `scp`

- `scp` 就是`secure copy`，是一个在 Linux 下用来进行远程拷贝文件的命令
- 它的地址格式与 ssh 基本相同，**需要注意的是**，在指定端口时用的是大写的`-p`而不是小写的

```shell
#把本地当前目录下的e1.py文件复制到远程家目录下的Desktop/e1.py
#注意：：后面的路径如果不是绝对路径，贝则以用户的家目录作为参照路径
$ scp -P port el.py usergremote:Desktop/el.py

#把远程家目录下的Desktop/e1.py文件复制到本地当前目录下的el.py
$ scp -P port usergremote:Desktop/el.py 8l.py

#加上-r选项可以传送文件夹
#把当前目录下的demo文件夹复制到远程家目录下的Desktop
$scp -r demo usergremote:Desktop

#把远程家目录下的Desktop复制到当前目录下的demo文件夹
$ scp -r usergremote:Desktop demo
```

| 选项 |                                              含义                                               |
| :--: | :---------------------------------------------------------------------------------------------: |
|  -r  | 若给出的源文件是目录文件，则 scp 将递归复利该目录下的所有子目录和文件，目标文件必须为一个目录名 |
|  -P  |                 若远程 SSH 服务器的端口不是 22，需要使用大写字母-P 选项指定端口                 |

> 注意：
>
> - `sc`这个终端命令只能在 Linux 或者`UNTX`系统下使用
> - 如果在`Windows`系统中，可以安装`Putty`，使用`pscp`命令行工具或者安装`Filezilla`使用`FTP`进行文件传输

`FileZilla`

- 官方网站：`https/www.filezilla.cn/download/client`
- `Filezilla`在传输文件时，使用的是 FTP 服务而不是 SSH 服务，因此端口号应该设置为`21`

### `SSH`高级

- 免密码登录

- 配置别名

  > 提示：有关 SSH 配置信息都保存在用户家目录下的.ssh 目录下

### 免密码登录

步骤：

- 配置公钥
  - 执行 ssh-keygen 即可生成 SSH 钥匙，一路回车即可
- 上传公钥到服务器
  - 执行`ssh-copy-id -p port user@remote`，可以让远程服务器记住我们的公钥

### 配置别名

每次都输入`ssh -p port user@remote`，时间久了会觉得很麻烦，特别是当`user`，`remote`和`port `都得输入，而且还不好记忆

而**配置别名**可以让我们进一步偷懒，譬如用：`ssh mac`来替代上面这么一长串，那么就在`~/.ssh/config`里面追加以下内容：

```shell
Host mac
	HostName ip地址
	User itheima
	Port 22
```

**保存之后，即可用 ssh mac 实现远程登录了，scp 同样可以使用**

## 命令行上传下载文件

### 上传文件

spc -P 端口号 本地文件 远程用户名:远程 IP:远程上传目录

```bash
scp -P 22 /Users/wslh/Downloads/alertmanager-0.24.0.linux-amd64.tar.gz root@42.192.55.206:/home/thell
```

### 下载文件

格式：scp -P 端口号 用户名@服务器地址:文件路径 本地路径

```bash
scp -P 322 root@42.192.55.206:/home/thell/text.txt /Users/wslh/Desktop
```
