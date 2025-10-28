# 使用less开发微信小程序

## `wxss`库编译指定目录

### 安装

```bash
npm install -g wxss
```

### 使用

```bash
`wxss` ./pages/index/index(源文件路径) ./pages/index/index(编译后文件路径)
```

优点：

- 会在指定目录下编译`less`文件为`wxss`文件
- 不会`vscode`的`easy-less`会把项目所有的文件都编译

缺点：

- 每次编译需要手动输入编译地址，比较麻烦

## `easy-less`编译`wxss`

### 安装

`vscode`扩展=\>`Easy LESS`

### 配置

1. 找到安装的Easy LESS=\>扩展设置=\>在`settings.json` 中编辑=\>添加对象如下代码

2. `ctrl+shift+p`=\>输入`setting`=\>首选项打开设置，添加对象如下代码

    ```javascript
    1. "less.compile": {
       "outExt": ".wxss"
       },
    ```

### 使用

保存`.less`文件即可自动编译到同目录下`.wxss`文件，如何有原来的`wxss`可能会覆盖

## 微信小程序原生支持

### 配置

```json
project.config.json`=\>`setting`=\>`useCompilerPlugins`=\>`["less","sass","typescript"]`
```

### 使用

在页面目录新建对应名称的`.less`文件，微信小程序会自动识别`.less`文件的样式

[官方地址](https://developers.weixin.qq.com/miniprogram/dev/devtools/projectconfig.html#项目配置文件)

# 总结

- 如何新项目建议直接使用原生支持配置

- 旧项目特别是几个人开发过的，之前有使用less样式，也有没有使用的，你也不清楚的情况下，可以使用`.wxss`插件来开发
- 只是做小程序开发可以使用`vscode`插件来开发比较方便
