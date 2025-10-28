# Vue2使用配置

## 安装

```bash
npm install sass-loader --save-dev

npm install node-sass --save-dev
```

## 配置

vue.config.js

```js
//1.“sass-loader”: “^8.0.0”
module.exports = {
    css: {
        loaderOptions: {
            sass: {
                // 全局sass变量	
                //sass-loader 8.0.0以前版本（包含）
                prependData: `@import "~@/assets/scss/index.scss";`
            }
        }
    },
}
//2.“sass-loader”: “^10.1.1”,
module.exports = {
    css: {
        loaderOptions: {
            sass: {
                // 全局sass变量	
                //sass-loader 新版本
                additionalData: `@import "~@/assets/scss/index.scss";`
            }
        }
    },
}
```

# vue3使用

官方说明:[地址](https://cn.vitejs.dev/guide/features.html#css)

CSS 预处理器[¶](https://cn.vitejs.dev/guide/features.html#css-pre-processors)

由于 Vite 的目标仅为现代浏览器，因此建议使用原生 CSS 变量和实现 CSSWG 草案的 PostCSS 插件（例如 [postcss-nesting](https://github.com/csstools/postcss-plugins/tree/main/plugins/postcss-nesting)）来编写简单的、符合未来标准的 CSS。

话虽如此，但 Vite 也同时提供了对 `.scss`, `.sass`, `.less`, `.styl` 和 `.stylus` 文件的内置支持。没有必要为它们安装特定的 Vite 插件，但必须安装相应的预处理器依赖：

```bash
# .scss and .sass
npm add -D sass

# .less
npm add -D less

# .styl and .stylus
npm add -D stylus
```

执行命令后就可以直接项目中使用,不需要配置

## 全局配置scss

index.scss

```bash
//计算pxtovw
@function vw($px) {
  // @return ($px / 750) * 100vw; //已经弃用
  @return calc($px / 750) * 100vw;
}

```

Vite.config.js

```bash
import { fileURLToPath, URL } from "node:url";

import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      "@": fileURLToPath(new URL("./src", import.meta.url)),
    },
  },
  css: {
    preprocessorOptions: {
      scss: {
        // '@import "@/assets/variables.scss"; @import "@/styles/mixin.scss";',全局配置scss文件
        additionalData: '@import "@/assets/scss/index.scss";',
      },
    },
  },
  server: {
    open: true,
  },
});

```

