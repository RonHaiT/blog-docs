---
title: BOM操作
date: 2021-05-07
categories: 
- Web前端
author: Pythl
tags:
- JavaScript
- Web前端
---
## 1.window:

- 获取窗口大小

  1. 获得完整窗口大小:

     window.outerWidth 和 window.outerHeight

  2. 获得文档显示区大小:

     window.innerWidth 和 window.innerHeight

- 打开和关闭窗口:

  window.open()和 window.close()

## 2.打开新链接 4 种方式:

1. 在当前窗口打开，可后退
   1. html: < a href="url" target="\_self">
   2. js: window.open("url", "\_self");
2. 在当前窗口打开，禁止后退

   js: location.replace("新 url")

3. 在新窗口打开，可同时打开多个

   html: < a href="url" target="\_blank">

   js: window.open("url", "\_blank");

4. 在新窗口打开，只能打开一个

   html: < a href="url" target="自定义窗口名">

   js: window.open("url", "自定义窗口名")

## 3.history:

1. 前进: history.go(n)
2. 后退: history.go(-n)
3. 刷新: history.go(0)

## 4.location:

1. 属性: 分段获得 url 中各个部分:
   - location.href 完整 url
   - location.protocol 协议
   - location.host 主机名+端口号
   - location.hostname 主机名
   - location.port 端口号
   - location.pathname 相对路径
   - location.search ?及其之后的查询字符串参数列表
   - location.hash #锚点地址
2. 方法:

   1. 在当前窗口打开，可后退：

      location.assign("新 url") 或 location.href="新 url"

   2. 在当前窗口打开，禁止后退:
   3. 刷新:

## 5.navigator

1. 查看浏览器的名称和版本号:

   navigator.userAgent

2. 查看浏览器中安装的插件列表:

   navigator.plugins
