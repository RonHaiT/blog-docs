# 数据解析

> 原理概述
>
> 解析的局部的文本内容都会在标签之间或者标签对应的属性中进行存储
>
> 进行指定标签的定位
>
> 标签或者标签对应的属性中存储的数据值进行提取（解析）

## 正则解析

## `BS4`

## `XPATH`

`xpath`解析原理：

1. 实例化一个`etree`的对象，且需要将被解析的页面源码数据加载到该对象中。
2. 调用`etree`对象中的`xpath`方法结合着`xpath`表达式实现标签的定位和内容的捕获。

### 安装

`pip install lxml`

### 使用

实例化一个`etree`对象：`from lxml import etree`

1. 将本地的`html`文档中的源码数据加载到`etree`对象中

   `ekree.parse（filePath）`

2. 可以将从互联网上获取的源码数据加载到该对象中

   `etree.HTML（'page_text'）`

3. `xpath("xpath表达式")`

   - /：表示的是从根节点开始定位。表示的是一个层级。

   - //：表示的是多个层级。可以表示从任意位置开始定位。

   - 属性定位：`//div[eclass=song']tag[eattrName="attrValue]`

   - 索引定位：`//div[eclass=t"song"]/p[3]`索引是从1开始的

   - 取文本

     - `/text()`：获取的是标签中直系的文本内容
     - `//text()`：标签中非直系的文本内容（所有的文本内容）

   - 取属性：

     `/@attrName ==>//img/@src`

## 乱码处理

1. `response.encoding='utf-8'`
2. `img_name.encode('iso-8859-1').decode('gbk')`
