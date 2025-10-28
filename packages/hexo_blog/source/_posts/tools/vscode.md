---
title: Vscode下载和使用
categories:
  - Tools
tags:
  - Vscode
  - 系统环境
index_img: /img/cover/cover2.jpg
date: "2019-06-08 10:32:05"
abbrlink: e85e856e
---

## VSCode 快速下载

> 下载慢，慢到无法下载

![](../../assets/image-20231004182444865.png)

1.  首先进入官方下载地址页面，点击下载。[VScode 官方地址](https://code.visualstudio.com/)
2.  找到官方下载的软件，复制下载地址，我用的是新版 edge 浏览器，如下图：
3.  用谷歌浏览器也是可右键复制下载地址,更改国内镜像地址前缀：http://vscode.cdn.azure.cn
4.  上面复制的地址为：`https://az764295.vo.msecnd.net`/stable/622cb03f7e070a9670c94bae1a45d78d7181fbd4/VSCodeUserSetup-x64-1.53.2.exe
5.  更改后的下载地址：
    `http://vscode.cdn.azure.cn`/stable/622cb03f7e070a9670c94bae1a45d78d7181fbd4/VSCodeUserSetup-x64-1.53.2.exe
    将更改的地址直接粘贴到浏览器即可下载，速度杠杆的。

![](../../img/assets/image-20231004182615553.png)

## VSCode 常用快捷键

### vscode 开发提升效率的快捷键

| 常用快捷键               | 使用效果                               |
| ------------------------ | -------------------------------------- |
| shift+alt+上下方向键     | 快速复制一行                           |
| ctrl+shift+k             | 快速删除一行                           |
| ctrl+1/2/3               | 快速分屏                               |
| alt+1/2/3 或 ctrl+tab    | 快速切换文件                           |
| ctrl+b                   | 快速显示/隐藏左侧边栏                  |
| 鼠标选中+f2              | 快速文件重命名                         |
| ctrl+b                   | 快速显示/隐藏左侧边栏                  |
| ctrl+z                   | 快速自动换行                           |
| ctrl+/                   | 快速注释                               |
| alt+鼠标左键             | 快速多行编辑                           |
| ctrl+~                   | 隐藏/显示终端                          |
| ctrl+/                   | 快速注释                               |
| ctrl+d                   | 快速选中当前整个单词                   |
| ctrl+f                   | 快速文件内容查找                       |
| ctrl+h                   | 快速文件内容替换                       |
| alt+up↑/down↓            | 快速移动当前行向上/下                  |
| ctrl+shift+enter         | 快速在当前行上方插入一行               |
| ctrl+home/end            | 快速跳转到文件头部/尾部                |
| shift+home/end           | 快速选中光标到行首/行尾文本            |
| ctrl+home/end            | 快速跳转到文件头部/尾部                |
| shift+left/right/up/down | 快速选中部分文字，不用鼠标             |
| ctrl+shift+k             | 快速删除当前行、删除搜狗输入法的快捷键 |

### vscode 快捷键

| 通用快捷键   | 使用效果               |
| ------------ | ---------------------- |
| ctrl+n       | 快速新建文件           |
| ctrl+shift+n | 快速新开窗口           |
| ctrl+w       | 快速关闭当前窗口       |
| ctrl+k+w     | 快速关闭所有已保存窗口 |
| ctrl+shift+n | 快速新开窗口           |
| ctrl+p       | .快速查找并打开文件    |
| ctrl+shift+f | 快速项目全局搜索       |
| ctrl+p       | .快速查找并打开文件    |
| ctrl+p       | .快速查找并打开文件    |

## VImium 快捷键

| o       | 显示多功能搜索框                 |
| ------- | -------------------------------- |
| O       | 搜索混合内容并在新标签页打开     |
| b       | 显示搜索框并搜索收藏夹的内容     |
| B       | 搜索收藏夹的内容并在新标签页打开 |
| T       | 在所有标签页中搜索               |
| shift+j | 上一个标签                       |
| shit+k  | 下一个标签                       |
| gg      | 滚动到顶部                       |
| G       | 滚动到底部                       |
| x       | 关闭                             |
| t       | 新建标签                         |
| /       | 页面中查找                       |
| j       | 向下滚动                         |
| y       | 向上滚动                         |
| h       | 向左滚动                         |
| l       | 向右滚动                         |
| r       | 刷新当前子页面                   |
| Fn+F    | 全屏                             |

## 常用插件

### 基础插件

- Auto Close Tag
- Auto Rename Tag
- Chinese (Simplified) (简体中文)
- Code Runner
- HTML CSS Support
- Live Server
- Prettier - Code formatter
- open in browser
- Project Manager
- sass
- Path Intellisense
- Image preview
- Emoji
- Color Highlight

### uniapp

uniapp 开发插件

- uni-create-view 一键创建页面、组件、分包

- uni-app-schemas `pages.json`语法提示

- uni-app-snippets

- better comments 条件编译注释高亮

- ```
  npm i @dcloudio/uni-helper-json 组件提示
  ```

- SCSS IntelliSense

- sass

- sass-loader@10

### Vue2

- vetur
- Vue VSCode Snippets

### Vue3

- Vue Language Features (Volar)
- TypeScript Vue Plugin (Volar)

## 配置文件

- 打开设置=>输入 setting.json=>输入配置内容

- 插件配置，打到安装的插件点击设置按钮=>输入配置内容

### pages.json 和 manifest.json 开发体验

我们打开`pages.json`和`manifest.json`，发现会报红，这是因为在`json`中是不能写注释的，而在`jsonc`是可以写注释的。

```json
// 配置uniapp语言的文件关联
    "files.associations": {
        "pages.json": "jsonc",
        "manifest.json": "jsonc"
    },
```

### 颜色块显示

```json
 //color-highlight配置
    "color-highlight.rgbWithNoFunctionLanguages": [
        "color-highlight.enable": true, // 开启插件
        // 颜色块的样式，这里我选择了跟VSCode中css差不多样子的颜色块，自己选择喜欢的就行
        "color-highlight.markerType": "dot-before",
        // 这个插件起效果的语言，这里设置只在jsonc起作用
        "color-highlight.languages": ["jsonc"],
        // 是否在旁边的滚条显示颜色，个人觉得不好看，关了
        "color-highlight.markRuler": false,
        // 是否匹配单词，如white，black
        "color-highlight.matchWords": false,
    ]
```

## 彻底删除 Vsocde

### MAC 删除

- **退出 VS code**

- **在启动台-其他中找到终端，并打开**

- **删除 Vs code 的配置文件，在终端输入下面这串命令，并按 Return 键**

  ```bash
  sudo rm -rf $HOME/Library/Application\ Support/Code
  ```

- **）删除 VS code 的拓展插件，在终端输入下面这串命令，并按 Return 键**

  ```bash
  sudo rm -rf $HOME/.vscode
  ```

- 重新下载

  Vscode 下载官山

### Windows 删除

控制面板卸载 Vscode

- `win + r` 打开运行
- `%appdata%` 回车
- 删除 `Code` 和 `Visual Studio Code` 文件夹
- 地址栏输入 `%userprofile%` 回车
- 删除 `.vscode` 文件夹

## 推荐主题

```base
One Dark Pro
```
