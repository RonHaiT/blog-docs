---
title: CSS之css插件04
categories:
  - CSS
tags:
  - CSS
abbrlink: c0b80399
index_img: /img/cover/css.png
date: 2018-04-24 10:32:05
---

## Antdv 配置

### checkbox 样式更改

```css
// 鼠标hover时候的颜色
/deep/ .ant-checkbox-wrapper:hover .ant-checkbox-inner,
/deep/ .ant-checkbox:hover .ant-checkbox-inner,
/deep/ .ant-checkbox-input:focus + .ant-checkbox-inner {
  border: 2px solid #be1e28 !important;
}
// 设置默认的颜色
/deep/ .ant-checkbox {
  .ant-checkbox-inner {
    border: 2px solid #e4e4e4;
    background-color: transparent;
  }
}
// 设置选中的颜色
/deep/ .ant-checkbox-checked .ant-checkbox-inner,
.ant-checkbox-indeterminate .ant-checkbox-inner {
  background-color: #be1e28;
  border: 2px solid #be1e28;
}
```

## 适配

### rem 适配

```css
(function(){
   var styleNode = document.createElement("style");
   var w = document.documentElement.clientWidth/16;
   styleNode.innerHTML = "html{font-size:"+w+"px!improant}";
   document.head.appendChild(styleNode)
 })()
```

### viewport 适配

```html
<html>
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="with=device-width " />
  </head>
</html>
```

```js
(function () {
  var targetW = 640;
  var scale = document.documentElement.clientWidth / targetW;
  var meta = document.querySelector("meta[name='viewport']");
  meta.content =
    "initial-scale=" +
    scale +
    ",minimum-scale=" +
    scale +
    "maximum-scale=" +
    scale +
    ",user-scalable=no";
})();
```

## 小程序开发样式

### wxss 库编译指定目录

#### 安装

```bash
npm install -g wxss
```

#### 使用

```bash
`wxss` ./pages/index/index(源文件路径) ./pages/index/index(编译后文件路径)
```

优点：

- 会在指定目录下编译`less`文件为`wxss`文件
- 不会`vscode`的`easy-less`会把项目所有的文件都编译

缺点：

- 每次编译需要手动输入编译地址，比较麻烦

### easy-less 编译 wxss

#### 安装

`vscode`扩展=\>`Easy LESS`

#### 配置

1. 找到安装的 Easy LESS=\>扩展设置=\>在`settings.json` 中编辑=\>添加对象如下代码

2. `ctrl+shift+p`=\>输入`setting`=\>首选项打开设置，添加对象如下代码

   ```javascript
   "less.compile": {
      "outExt": ".wxss"
      },
   ```

#### 使用

保存`.less`文件即可自动编译到同目录下`.wxss`文件，如何有原来的`wxss`可能会覆盖

### 微信小程序原生支持

#### 配置

project.config.json`=\>`setting`=\>`useCompilerPlugins`=\>`["less","sass","typescript"]`

#### 使用

在页面目录新建对应名称的`.less`文件，微信小程序会自动识别`.less`文件的样式

[官方地址](https://developers.weixin.qq.com/miniprogram/dev/devtools/projectconfig.html#%E9%A1%B9%E7%9B%AE%E9%85%8D%E7%BD%AE%E6%96%87%E4%BB%B6)

### 总结

- 如何新项目建议直接使用原生支持配置

- 旧项目特别是几个人开发过的，之前有使用 less 样式，也有没有使用的，你也不清楚的情况下，可以使用`.wxss`插件来开发
- 只是做小程序开发可以使用`vscode`插件来开发比较方便
