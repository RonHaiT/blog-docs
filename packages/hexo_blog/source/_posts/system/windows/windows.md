---
title: Windows 添加系统环境
categories:
  - System
tags:
  - Windows
index_img: /img/cover/markdown.webp
date: "2019-04-01 10:32:05"
abbrlink: c68c0969
---

1. 右击我的电脑->属性-> 高级系统设置
2. 选择环境变量

   - thell 的用户变量为个人账户使用
   - 系统变量为全部用户可使用，建议自己的个人电脑直接添加用户变量，安装软件时勾选的及时默认的用户变量

3. 点击编辑->新建->输入你的软件命令路径即可

## WIN10 系统激活

[激活方法](http://www.xitongcheng.com/jiaocheng/xtazjc_article_35407.html)

## windows 设置别名

1. win 输入 cmd 打开文件位置

   设置快捷键 ctrl+shit+T

2. 新建 bat 文件 cmd-auto.bat

   ```bash
   # $*是后续还有参数 @doskey不显示命令本身
   @echo off
   doskey nd=npm run dev
   doskey ndj=npm run dev:jiulongpo
   doskey nds=npm run dev:district
   doskey ndh=npm run dev:high-tech
   doskey ndd=npm run dev:daobao-match
   ```

3. win+r，键入 regedit，进入地址：计算机\HKEY_CURRENT_USER\Software\Microsoft\Command Processor

4. 重启 cmd 即可用，vscode 不可用
