# 安装Electron

>  需要node环境,[下载地址](https://nodejs.org/en/download)

npm安装

```bash
mkdir my-electron-app && cd my-electron-app
npm init
npm install --save-dev electron
```

yarn安装

```bash
mkdir my-electron-app && cd my-electron-app
yarn init
yarn add --dev electron
```

配置运行

 [`package.json`](https://docs.npmjs.com/cli/v7/using-npm/scripts)

```bash
{
  "scripts": {
    "dev": "electron ."
  }
}
```

## 保存自动启动

全局安装 nodemon,[官网地址](https://nodemon.io/) [nodemon Github](https://github.com/remy/nodemon/)

```bash
npm install -g nodemon
```

配置 package.json启动

```bash
{
  "scripts": {
    "dev": "nodemon --exec electron ."
  }
}
```

添加nodemon.json配置文件

```bash
{
  "restartable": "rs",
  "ignore": [
    ".git",
    "node_modules/**/node_modules"
  ],
  "verbose": true,
  "execMap": {
    "js": "node --harmony"
  },
  "events": {
    "restart": "osascript -e 'display notification \"App restarted due to:\n'$FILENAME'\" with title \"nodemon\"'"
  },
  "watch": [
    "test/fixtures/",
    "test/samples/"
  ],
  "env": {
    "NODE_ENV": "development"
  },
  "ext": "js,json,css"
}
```



## 安装慢配置

> #加速下载
>
> npm config set ELECTRON_MIRROR https://npmmirror.com/mirrors/electron/
>
> $加速打包
>
>  npm config set ELECTRON_BUILDER_BINARIES_MIRROR http://npmmirror.com/mirrors/electron-builder-binaries/

### window系统

设置cmd的快捷键

> C:\Users\用户名\.npmrc
>
> winr+R 输入 %userprofile% 快速打开 

```bash
# npm淘宝源
registry=https://registry.npmmirror.com/
# electron 国内镜像
ELECTRON_MIRROR=https://npmmirror.com/mirrors/electron/
# electron-builder 国内镜像
ELECTRON_BUILDER_BINARIES_MIRROR=https://npmmirror.com/mirrors/electron-builder-binaries
```

### mac系统

进去用户目录,执行命令open .npmrc增加以下语句

```bash
# npm淘宝源
registry=https://registry.npmmirror.com/
# electron 国内镜像
electron_mirror=https://cdn.npm.taobao.org/dist/electron/ 
# electron-builder 国内镜像
ELECTRON_BUILDER_BINARIES_MIRROR=https://npmmirror.com/mirrors/electron-builder-binaries
```

# 进程通信

