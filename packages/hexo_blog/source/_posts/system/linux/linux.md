---
title: Linux常用命令
categories:
  - System
tags:
  - Linux
  - Centos7
index_img: /img/cover/linux.webp
abbrlink: d0edc1ed
date: 2019-07-29 10:32:05
---

### 创建目录

命令：`mkdir`

来源：系统

```bash
[root@pythl ~]#  mkdir -p 斗鱼/lol 虎牙/农药
# -p多层级创建目录
```

### 生成树

命令：`tree`

来源：`yum`

```bash
[root@pythl ~]# tree -N
.
├── anaconda-ks.cfg
├── 斗鱼
│   └── lol
└── 虎牙
    └── 农药

4 directories, 1 file
# 加参数N可以显示中文目录
```

### 帮助命令

命令：`man / --help`

来源：系统

```bash
#方法1：
[root@pythl ~]# man --help
#方法2：
[root@pythl ~]# mkdir --help
Usage: mkdir [OPTION]... DIRECTORY...
Create the DIRECTORY(ies), if they do not already exist.

Mandatory arguments to long options are mandatory for short options too.
  -m, --mode=MODE   set file mode (as in chmod), not a=rwx - umask
  -p, --parents     no error if existing, make parent directories as needed
  -v, --verbose     print a message for each created directory
  -Z                   set SELinux security context of each created directory
                         to the default type
      --context[=CTX]  like -Z, or if CTX is specified then set the SELinux
                         or SMACK security context to CTX
      --help     display this help and exit
      --version  output version information and exit

GNU coreutils online help: <http://www.gnu.org/software/coreutils/>
For complete documentation, run: info coreutils 'mkdir invocation'
#方法3：
在线查询：http://linux.51yip.com/
```

### 输出

命令：`echo`

来源：系统

```bash
#方式一：输出信息
[root@pythl ~]# echo "pythl.com是个好网站"
pythl.com是个好网站
#方式二：输出变量
[root@pythl ~]# name="晚生隆海"
[root@pythl ~]# echo $name
晚生隆海

[root@pythl ~]# echo $PATH
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/root/bin
#单引号中的内容，仅仅就是个字符串了，不识别任何其他的特殊符号
#双引号中的内容，能够识别特殊符号，以及变量
```

### 查找系统

命令：`which`

来源：系统

```bash
[root@pythl ~]# which python
/usr/bin/python

[root@pythl ~]# which ls
alias ls='ls --color=auto'
        /usr/bin/ls
```

### 全局配置

`/etc/profile` 使用 shell 脚本语言编写

编辑这个文件，写入你想永久生效的变量和值，系统每次开机都会读取这个文件，让其生效

```bash
###这是自定义的变量，每次开机都能够读取了，第一条是设置系统中文的变量
export LC_ALL=zh_CN.UTF-8  #打开注释，系统支持中文
#export LC_ALL=en_US.UTF-8  #打开注释，系统就支持英文了
```

### PATH 变量

PATH 就是定义一些常用的软件可执行命令的目录，放入系统中，可以快捷的查询，而不需要每次都输入绝对路径

```bash
[root@s25linux tmp]# echo $PATH
/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin:/root/bin

# 注意，PATH的路径，是有先后顺序的，从左往右，读取的
# 如果编译安装了一个python3，装在了 /opt/python36/目录下，怎么添加PATH？

#这个变量赋值的代码，就是添加python3到环境变量中了
PATH="/opt/python36/bin/:/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin:"

# 由于上述变量赋值的操作，只是临时生效，我们想永久的更改PATH的值，还得修改/etc/profile
vim  /etc/profile #打开文件，在文件末尾，添加PATH值的修改
PATH="/opt/python36/bin/:/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin:"
```

### vim

命令：`vim`

来源：`yum`

```bash
#vim的使用流程
#第一步：vim  first.py  ，此时会进入命令模式，按下字母 i，进入编辑模式
#第二步：想要退出编辑模式，按下键盘的esc，回到命令模式
#第三部：此时输入 shfit+冒号，输入一个英文的冒号，进入底线命令模式
#第四步：输入 :wq!  ，write写入内容，quit退出vim  ！ 强制性的操作
#:wq!  强制保存写入退出vim
#:q!  强制不保存内容，直接退出
```

- a,i,o 进入插入模式

- vim 常用快捷键

  在命令模式下，常用的指令

  - $快速移动到行尾
  - 0 快速移动到行首
  - x 删除光标所在的字符
  - g 移动到文件的第一行
  - G 移动到文件的最后一行
  - /string 你要从文件开头寻找的内容，例如 /to 找出文件中所有的 to 字符，按下 n 键，跳转到下一个匹配的字符
  - ?string 从文件的第行，向上搜索字符串信息
  - yy 复制光标当前行
  - 3yy 复制光标后 3 行
  - p 打印 yy 所复制的内容 （可以理解为粘贴）
  - dd 删除光标所在行
  - 4dd 删除光标向下的 4 行内容
  - dG 删除光标当前行，到行尾的所有内容
  - u 就是撤销上一次的动作

- 底线命令模式下

  - :wq!
  - :q! 不保存退出
  - :数字 快速的定位到某一行
  - :set nu 显示 vim 的行号

### 查看文本

命令：`cat `head` `tail`

来源：`yum`

```bash
[root@pythl ~]# cat /etc/profile
# /etc/profile

# System wide environment and startup programs, for login setup
# Functions and aliases go in /etc/bashrc

# It's NOT a good idea to change this file unless you know what you
# are doing. It's much better to create a custom.sh shell script in
# /etc/profile.d/ to make custom changes to your environment, as this
# will prevent the need for merging in future updates.


[root@s25linux tmp]# cat first.py
# #!coding:utf-8
# print ("你看这个灯，它又大又亮")
```

```bash
# -n显示行号
[root@pythl ~]# cat -n /etc/profile
     1  # /etc/profile
     2
     3  # System wide environment and startup programs, for login setup
     4  # Functions and aliases go in /etc/bashrc
     5
     6  # It's NOT a good idea to change this file unless you know what you
     7  # are doing. It's much better to create a custom.sh shell script in
     8  # /etc/profile.d/ to make custom changes to your environment, as this
     9  # will prevent the need for merging in future updates.

```

### 重定向

定向输入：>

追加输入：>>

```bash
[root@pythl ~]# cat >> second.py << EOF
> #!coding:utf-8
> print("测试文本输入")
> EOF  #结束命令
```

### cp

拷贝一个文件或文件夹

来源：系统

```bash
[root@pythl ~]# ls
anaconda-ks.cfg  second.py  斗鱼  虎牙  迪斯科.txt
[root@pythl ~]# cp 斗鱼 新斗鱼
cp: omitting directory ‘斗鱼’
[root@pythl ~]# cp -r 斗鱼 新斗鱼
[root@pythl ~]# ls
anaconda-ks.cfg  second.py  斗鱼  新斗鱼  虎牙  迪斯科.txt
```

### mv

移动一个文件或文件夹/重命名

来源：系统

`mv  你要移动的文件或是文件夹       移动之后的目录名(如果文件夹存在，则移动，不存在是改名)`

```bash
[root@pythl ~]# ls
anaconda-ks.cfg  second.py  斗鱼  新斗鱼  虎牙  迪斯科.txt
[root@pythl ~]# mv 斗鱼  douyu
[root@pythl ~]# ls
anaconda-ks.cfg  douyu  second.py  新斗鱼  虎牙  迪斯科.txt
```

别名

命令：`alias`

来源：系统

```bash
[root@pythl ~]# alias
alias cp='cp -i'
alias egrep='egrep --color=auto'
alias fgrep='fgrep --color=auto'
alias grep='grep --color=auto'
alias l.='ls -d .* --color=auto'
alias ll='ls -l --color=auto'
alias ls='ls --color=auto'
alias mv='mv -i'
alias rm='rm -i'
alias which='alias | /usr/bin/which --tty-only --read-alias --show-dot --show-tilde'


#当你敲下start就是在执行后面的长串命令，很方便
alias start="python3  /home/mysite/manager.py runserver  0.0.0.0:8000"

#alias永久生效
cat /root/.bashrc
source /root/.bashrc
```

### find

命令：`find`

来源：系统

语法：

​ find 位置 -type 你要的文件类型是什么 -size 你要的文件内容多大 -name 你要的内容名字是什么

- -type f 是找普通文本文件
- -type d 是找 文件夹 类型
- -name 是指定文件的名字内容

```bash
#查找所有的txt文件
[root@pythl tmp]# find / -name "*.txt"
/etc/pki/nssdb/pkcs11.txt
/root/迪斯科.txt
/var/cache/yum/x86_64/7/timedhosts.txt
/usr/lib/firmware/TDA7706_OM_v2.5.1_boot.txt

[root@pythl tmp]# find /etc -type f -name "ifcfg*"
/etc/sysconfig/network-scripts/ifcfg-lo
/etc/sysconfig/network-scripts/ifcfg-ens33

```

```bash
1.准备好测试的数据，在/tmp目录下
mkdir  /tmp/python{1..5}  #在/tmp目录下 创建 出 python1  ptyhon2 ... python5
touch  /tmp/python_{a..d}  #在/tmp目录下创建出 python_a   ptyhon_b ..  python_d  几个文件

[root@s25linux tmp]# find  /  -size +10M  -name "*.txt"
/tmp/python2.txt
/tmp/python3.txt
```

### ls

命令：`ls`

参数：

- -h 显示大小
- -l 显示详细信息

### 管道符

命令：|

### grep

命令：`grep`

参数：

- -i 忽略大小写
- -n 显示行号
- -v 反转结果
- 空白行 “^$”
- "^#"注释行

```bash
#过滤空白行和注释开头的
[root@s25linux tmp]# grep -v  "^#"   test.txt | grep -v "^$"
#发送-r发送文件夹
[root@pythl_53 ~]# scp -r 新斗鱼/ root@192.168.2.51:/root/
root@192.168.2.51's password:
```

### scp

在 2 台 linux 机器(macos)之间，通过网络安全的传输文件，文件夹

### lrzsz

来源：`yum install  lrzsz -y `

用于 windows(基于 xshell 工具)和 linux 之间互相传递文件

```bash
#安装好lrzsz之后，就存在了2个命令   一个是 rz  一个是sz
rz  #直接输入rz命令，能够蹦出一个弹窗，接收windows的资料
sz  文件  #发送linux的一个文件，发给 windows某个位置，也是出现一个弹窗
```

### du

统计文件的大小

```bash
[root@pythl_53 ~]# du -sh /etc
32M     /etc

[root@pythl_53 ~]# du -h
0       ./.pki/nssdb
0       ./.pki
0       ./.elinks
0       ./虎牙/农药
0       ./虎牙
0       ./新斗鱼/lol
0       ./新斗鱼
0       ./douyu/lol
4.0K    ./douyu
4.0K    ./.ssh
48K     .
```

### top

linux 的资源管理器 就是 top 命令

动态的进程信息如：cpu、内存，网络，磁盘 io 等使用情况 ，也就是一个资源管理器

![image-20220623143940444](https://img.pythl.com/doc/image-20220623143940444.png)

```bash
第一行 (uptime)
系统时间 主机运行时间 用户连接数(who) 系统1，5，15分钟的平均负载

第二行:进程信息
进程总数 正在运行的进程数 睡眠的进程数 停止的进程数 僵尸进程数

第三行:cpu信息
1.5 us：用户空间所占CPU百分比
0.9 sy：内核空间占用CPU百分比
0.0 ni：用户进程空间内改变过优先级的进程占用CPU百分比
97.5 id：空闲CPU百分比
0.2 wa：等待输入输出的CPU时间百分比
0.0 hi：硬件CPU中断占用百分比
0.0 si：软中断占用百分比
0.0 st：虚拟机占用百分比

第四行：内存信息（与第五行的信息类似与free命令）
total：物理内存总量
used：已使用的内存总量
free：空闲的内存总量（free+used=total）
buffers：用作内核缓存的内存量

第五行：swap信息
total：交换分区总量
used：已使用的交换分区总量
free：空闲交换区总量
cached Mem：缓冲的交换区总量，内存中的内容被换出到交换区，然后又被换入到内存，但是使用过的交换区没有被覆盖，交换区的这些内容已存在于内存中的交换区的大小，相应的内存再次被换出时可不必再对交换区写入。
```

### ps

用于查看 linux 进程信息的命令

```bash
[root@pythl_53 ~]# ps -ef | grep 'vim'
root       1766   1706  0 02:43 pts/0    00:00:00 grep --color=auto vim
[root@pythl_53 ~]# ps -ef | grep 'nginx'
root       1768   1706  0 02:43 pts/0    00:00:00 grep --color=auto nginx
```

### kill

杀死进程的命令

```bash
kill   进程的id号

如果遇见卡死的进程，杀不掉，就发送 -9  强制的信号

kill -9  pid
```

### netstat

查看 linux 的网络端口情况

```bash

[root@pythl_53 ~]# netstat -tunlp
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN      1063/sshd
tcp        0      0 127.0.0.1:25            0.0.0.0:*               LISTEN      1310/master
tcp6       0      0 :::22                   :::*                    LISTEN      1063/sshd
tcp6       0      0 ::1:25                  :::*                    LISTEN      1310/master
udp        0      0 0.0.0.0:68              0.0.0.0:*                           875/dhclient
udp        0      0 127.0.0.1:323           0.0.0.0:*                           716/chronyd
udp6       0      0 ::1:323                 :::*                                716/chronyd

[root@pythl_53 ~]# netstat -tunlp | grep 'ssh'
tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN      1063/sshd
tcp6       0      0 :::22                   :::*                    LISTEN      1063/sshd

```

## useradd

创建一个普通用户

```bash
[root@pythl_51 ~]# useradd pythl
```

## passwd

给一个用户设置一个密码/更改密码

```bash
[root@pythl_51 ~]# passwd pythl
更改用户 pythl 的密码 。
```

## userdel

删除一个用户

```bash
[root@pythl_51 ~]# userdel -rf caixukun
```

## su -

用户切换

```bash
[root@pythl_51 ~]# su - pythl
# -必须加上，完全的环境变量切换，正确切换方式
[pythl@pythl_51 root]$ su root
密码：
```

## sudo

临时赋予 root 权限，需要输入 root 密码

使用配置流程

```bash
#1.使用visudo命令，修改配置文件，添加你允许执行sudo命令的用户
[root@pythl_51 ~]# visudo
#2.增加能使用sudo的用户
99 ## Allow root to run any commands anywhere
100 root    ALL=(ALL)       ALL
101 pythl   All=(ALL)       All
#3.保存退出之后，即可使用sudo命令了
sudo  ls /root
```

```bash
[pythl@pythl_51 ~]$ cd /root
-bash: cd: /root: 权限不够
[pythl@pythl_51 ~]$ sudo cd /root

我们信任您已经从系统管理员那里了解了日常注意事项。
总结起来无外乎这三点：

    #1) 尊重别人的隐私。
    #2) 输入前要先考虑(后果和风险)。
    #3) 权力越大，责任越大。

[sudo] pythl 的密码：
```

## id

查看 用户 id

```bash
[root@pythl_53 ~]# id
uid=0(root) gid=0(root) 组=0(root) 环境=unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023
[root@pythl_53 ~]# su caixukun
[caixukun@pythl_53 root]$ id
uid=1000(caixukun) gid=1000(caixukun) 组=1000(caixukun) 环境=unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023
```
