# vue-cli配置



1. 使用vue inspect > output.js可以查看到Vue脚手架的默认配置。
2. 使用vue.config.js可以对脚手架进行个性化定制，详情见：https://cli.vuejs.org/zh

# 配置开发输出

## 安装插件

```javascript
npm install babel-plugin-transform-remove-console --save-dev
```

## 开发生产都忽略

安装babel-plugin-transform-remove-console开发依赖，然后在项目的`babel.config.js`的plugin中添加节点。再build就不会有console警告了。
如下配置无论在开发环境还是生产环境都会去掉所有的console输出语句。

````javascript
module.exports = {
  presets: [],
  plugins: ['transform-remove-console'],//忽略配置
  env: {
    development: {
      plugins: ["dynamic-import-node"],
    },
  },
};
````

## 生产忽略

```javascript
// 项目在发布时需要用到的babel插件数组
const prodPlugins = [];
// 如果当前是生产环境，则使用去掉console的插件
if (process.env.NODE_ENV === "production") {
  prodPlugins.push("transform-remove-console");
}
module.exports = {
  presets: [],
  plugins: [...prodPlugins],//生产配置
  env: {
    development: {
      plugins: ["dynamic-import-node"],
    },
  },
};

```

# 配置代理

### 方法一

​	在vue.config.js中添加如下配置：

```js
devServer:{
  proxy:"http://localhost:5000"
}
```

说明：

1. 优点：配置简单，请求资源时直接发给前端（8080）即可。
2. 缺点：不能配置多个代理，不能灵活的控制请求是否走代理。
3. 工作方式：若按照上述配置代理，当请求了前端不存在的资源时，那么该请求会转发给服务器 （优先匹配前端资源）

### 方法二

​	编写vue.config.js配置具体代理规则：

```js
module.exports = {
	devServer: {
      proxy: {
      '/api1': {// 匹配所有以 '/api1'开头的请求路径
        target: 'http://localhost:5000',// 代理目标的基础路径
        changeOrigin: true,
        pathRewrite: {'^/api1': ''}
      },
      '/api2': {// 匹配所有以 '/api2'开头的请求路径
        target: 'http://localhost:5001',// 代理目标的基础路径
        changeOrigin: true,
        pathRewrite: {'^/api2': ''}
      }
    }
  }
}
/*
   changeOrigin设置为true时，服务器收到的请求头中的host为：localhost:5000
   changeOrigin设置为false时，服务器收到的请求头中的host为：localhost:8080
   changeOrigin默认值为true
*/
```

说明：

1. 优点：可以配置多个代理，且可以灵活的控制请求是否走代理。
2. 缺点：配置略微繁琐，请求资源时必须加前缀。

# 配置src别名

项目根目录下创建jsconfig.json，添加如下配置

```json
{
  "compilerOptions": {
    "baseUrl": "./",
    "paths": {
      "@/*": ["src/*"]
    }
  },
  "exclude": ["node_modules", "dist"]
}

```

# 配置项目自动打开

```javascript
  "scripts": {
    "dev": "vue-cli-service serve --open",--添加open参数
    "build": "vue-cli-service build",
    "lint": "vue-cli-service lint"
  },
```

# 关闭lint校验

项目根目录下创建`vue.config.js`文件，添加如下配置

```javascript
module.exports = {
  //关闭eslint
  lintOnSave: false,
};
```

# 请求响应进度条

安装

`npm install nprogress --save `，封装的axios的请求拦截器和响应拦截器增加start和done方法

```javascript
import axios from "axios";
import config from "./config";
import nprogress from "nprogress";
import "nprogress/nprogress.css";
const requests = axios.create(config);
//请求拦截器
requests.interceptors.request.use(
  (config) => {
    nprogress.start();
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);
//响应拦截器
requests.interceptors.response.use(
  (response) => {
    nprogress.done();
    return response.data;
  },
  (error) => {
    return Promise.reject(error);
  }
);
export default requests;

```

