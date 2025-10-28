# 环境配置

## 自动导入插件

`unplugin-auto-import`

[官方文档](https://github.com/antfu/unplugin-auto-import)

[配置文档](https://www.jb51.net/article/258642.htm)

### 安装

首先安装`unplugin-auto-import`

```js
npm i -D unplugin-auto-import
```

### vite配置

在`vite.config.ts`配置

```json
import { fileURLToPath, URL } from "node:url";
//导入自动引入ref等
import AutoImport from "unplugin-auto-import/vite";
import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [
    vue(),
    //新增unplugin-auto-import配置
    AutoImport({
      // targets to transform
      include: [
        /\.[tj]sx?$/, // .ts, .tsx, .js, .jsx
        /\.vue$/,
        /\.vue\?vue/, // .vue
        /\.md$/, // .md
      ],

      // global imports to register
      imports: [
        // presets
        "vue",
        "vue-router",
        // custom
        {
          "@vueuse/core": [
            // named imports
            "useMouse", // import { useMouse } from '@vueuse/core',
            // alias
            ["useFetch", "useMyFetch"], // import { useFetch as useMyFetch } from '@vueuse/core',
          ],
          axios: [
            // default imports
            ["default", "axios"], // import { default as axios } from 'axios',
          ],
          "[package-name]": [
            "[import-names]",
            // alias
            ["[from]", "[alias]"],
          ],
        },
      ],

      // Auto import for module exports under directories
      // by default it only scan one level of modules under the directory
      dirs: [
        // './hooks',
        // './composables' // only root modules
        // './composables/**', // all nested modules
        // ...
      ],

      // Filepath to generate corresponding .d.ts file.
      // Defaults to './auto-imports.d.ts' when `typescript` is installed locally.
      // Set `false` to disable.
      dts: "./auto-imports.d.ts",

      // Auto import inside Vue template
      // see https://github.com/unjs/unimport/pull/15 and https://github.com/unjs/unimport/pull/72
      vueTemplate: false,

      // Custom resolvers, compatible with `unplugin-vue-components`
      // see https://github.com/antfu/unplugin-auto-import/pull/23/
      resolvers: [
        /* ... */
      ],

      // Generate corresponding .eslintrc-auto-import.json file.
      // eslint globals Docs - https://eslint.org/docs/user-guide/configuring/language-options#specifying-globals
      eslintrc: {
        enabled: false, // Default `false`
        filepath: "./.eslintrc-auto-import.json", // Default `./.eslintrc-auto-import.json`
        globalsPropValue: true, // Default `true`, (true | false | 'readonly' | 'readable' | 'writable' | 'writeable')
      },
    }),
  ],
  resolve: {
    alias: {
      "@": fileURLToPath(new URL("./src", import.meta.url)),
    },
  },
});

```

### Eslint报销

`eslint`报销处理配置，在`tsconfig.json`中增加代码：`./auto-imports.d.ts`

```json
{
  "extends": "@vue/tsconfig/tsconfig.web.json",
  "include": [
      "env.d.ts", 
      "src/**/*", 
      "src/**/*.vue", 
      "./auto-imports.d.ts",//新增eslint报销
  ],
  "compilerOptions": {
    "baseUrl": ".",
    "paths": {
      "@/*": ["./src/*"]
    }
  },

  "references": [
    {
      "path": "./tsconfig.config.json"
    }
  ]
}

```

## Less、scss配置

[官方文档](https://cn.vitejs.dev/guide/features.html#css)

```bash
# .scss and .sass
npm add -D sass

# .less
npm add -D less

# .styl and .stylus
npm add -D stylus

#删除插件用remove
npm remove -D sass
```

## Google响应式数据显示

配置前

![image-20221104111709067](https://img.pythl.com/doc/image-20221104111709067.png)

配置后

![image-20221104111745425](https://img.pythl.com/doc/image-20221104111745425.png)

配置方法

打开控制面板按F1，打开设置找到`Enable custom formatters`，如下图：

![image-20221104111918732](https://img.pythl.com/doc/image-20221104111918732.png)

## Element-Plus使用

[官方地址](https://element-plus.gitee.io/zh-CN/guide/quickstart.html)

### 安装

```bash
# 选择一个你喜欢的包管理器

# NPM
$ npm install element-plus --save

# Yarn
$ yarn add element-plus

# pnpm
$ pnpm install element-plus
```

### 按需加载

```bash
npm install -D unplugin-vue-components unplugin-auto-import
```

配置

```json
import { fileURLToPath, URL } from "node:url";
import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";

//导入自动引入ref等
import AutoImport from "unplugin-auto-import/vite";
//按需引入Element-plus
import Components from "unplugin-vue-components/vite";
import { ElementPlusResolver } from "unplugin-vue-components/resolvers";

// https://vitejs.dev/config/
export default defineConfig({
  //AutoImport({ imports: ["vue", "vue-router"] })配置自动vue和vue-router
  plugins: [
    vue(),
    AutoImport({
      // targets to transform
      include: [
        /\.[tj]sx?$/, // .ts, .tsx, .js, .jsx
        /\.vue$/,
        /\.vue\?vue/, // .vue
        /\.md$/, // .md
      ],

      // global imports to register
      imports: [
        // presets
        "vue",
        "vue-router",
        // custom
        {
          "@vueuse/core": [
            // named imports
            "useMouse", // import { useMouse } from '@vueuse/core',
            // alias
            ["useFetch", "useMyFetch"], // import { useFetch as useMyFetch } from '@vueuse/core',
          ],
          axios: [
            // default imports
            ["default", "axios"], // import { default as axios } from 'axios',
          ],
          "[package-name]": [
            "[import-names]",
            // alias
            ["[from]", "[alias]"],
          ],
        },
      ],

      // Auto import for module exports under directories
      // by default it only scan one level of modules under the directory
      dirs: [
        // './hooks',
        // './composables' // only root modules
        // './composables/**', // all nested modules
        // ...
      ],

      // Filepath to generate corresponding .d.ts file.
      // Defaults to './auto-imports.d.ts' when `typescript` is installed locally.
      // Set `false` to disable.
      dts: "./auto-imports.d.ts",

      // Auto import inside Vue template
      // see https://github.com/unjs/unimport/pull/15 and https://github.com/unjs/unimport/pull/72
      vueTemplate: false,

      // Custom resolvers, compatible with `unplugin-vue-components`
      // see https://github.com/antfu/unplugin-auto-import/pull/23/
      //配置1element-plus自动引入
      resolvers: [ElementPlusResolver()],

      // Generate corresponding .eslintrc-auto-import.json file.
      // eslint globals Docs - https://eslint.org/docs/user-guide/configuring/language-options#specifying-globals
      eslintrc: {
        enabled: false, // Default `false`
        filepath: "./.eslintrc-auto-import.json", // Default `./.eslintrc-auto-import.json`
        globalsPropValue: true, // Default `true`, (true | false | 'readonly' | 'readable' | 'writable' | 'writeable')
      },
    }),
    //配置2element-plus自动引入
    Components({
      resolvers: [ElementPlusResolver()],
    }),
  ],
  resolve: {
    alias: {
      "@": fileURLToPath(new URL("./src", import.meta.url)),
    },
  },
});

```

配置eslint

```json
{
  "extends": "@vue/tsconfig/tsconfig.web.json",
  "include": [
    "env.d.ts",
    "src/**/*",
    "src/**/*.vue",
    "./auto-imports.d.ts", //自动引入eslint校验
    "./components.d.ts" //elemenui-pluseslint校验
  ],
  "compilerOptions": {
    "baseUrl": ".",
    "paths": {
      "@/*": ["./src/*"]
    }
  },

  "references": [
    {
      "path": "./tsconfig.config.json"
    }
  ]
}
```

### 配置主题

[官方文档](https://element-plus.gitee.io/zh-CN/guide/theming.html#%E5%A6%82%E4%BD%95%E8%A6%86%E7%9B%96%E5%AE%83%EF%BC%9F)

[主题变量](https://github.com/element-plus/element-plus/blob/dev/packages/theme-chalk/src/common/var.scss)第15行

如果你正在使用vite，并且你想在按需导入时自定义主题。

使用 `scss.additionalData` 来编译所有应用 scss 变量的组件。

```tsx
//1.在definConfig增加css配置，跟plugins平级
  css: {
    preprocessorOptions: {
      scss: {
        additionalData: `@use "@/assets/styles/scss/index.scss" as *;`,
      },
    },
  },
//2.增加对象设置自动引入
    Components({
      resolvers: [
        ElementPlusResolver({
          importStyle: "sass",
          directives: true,
          version: "2.1.5",
        }),
      ],
    }),
```

## AntDV使用

### 安装3.2.15

```bash
$ npm install ant-design-vue --save
#或
$ yarn add ant-design-vue
$ npm add -D less
```

### 注册使用

**全局完整注册**

```bash
import { createApp } from 'vue';
import Antd from 'ant-design-vue';
import App from './App';
import 'ant-design-vue/dist/antd.less';

const app = createApp(App);

app.use(Antd).mount('#app');
```

以上代码便完成了 Antd 的全局注册。需要注意的是，样式文件需要单独引入。

**全局部分注册**

```jsx
import { createApp } from 'vue';
import { Button, message } from 'ant-design-vue';
import App from './App';

const app = createApp(App);

/* 会自动注册 Button 下的子组件, 例如 Button.Group */
app.use(Button).mount('#app');

app.config.globalProperties.$message = message;
```

**局部注册组件**

此种方式需要分别注册组件子组件，如 Button、ButtonGroup，并且注册后仅在当前组件中有效。所以我们推荐使用上述两种方式。

```html
<template>
  <a-button>Add</a-button>
</template>
<script>
  import { Button } from 'ant-design-vue';
  const ButtonGroup = Button.Group;

  export default {
    components: {
      AButton: Button,
      AButtonGroup: ButtonGroup,
    },
  };
</script>
```

### 按需加载

```tsx
$ npm i unplugin-vue-components -D
$ npm i -D unplugin-auto-import
```

unplugin-vue-components[组件文档](https://github.com/antfu/unplugin-vue-components)，Vant、ELE-PLUS、AntDV用法相同

如果你使用的 Vite，你可以使用 [unplugin-vue-components](https://github.com/antfu/unplugin-vue-components) 来进行按需加载。但是此插件无法处理非组件模块，如 message，这种组件需要手动加载：

```ts
import { message } from 'ant-design-vue';
import 'ant-design-vue/es/message/style/css'; //vite只能用 ant-design-vue/es 而非 ant-design-vue/lib
```

vite.config.ts

```ts
import { fileURLToPath, URL } from "node:url";

//导入自动引入ref等vue方法
import AutoImport from "unplugin-auto-import/vite";
//引入注册组件
import Components from "unplugin-vue-components/vite";
//引入AntD
import { AntDesignVueResolver } from "unplugin-vue-components/resolvers";

import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";

export default defineConfig({
  plugins: [
    vue(),
    //"unplugin-vue-components配置，antdv按需加载
    Components({
      /* options */
      resolvers: [AntDesignVueResolver()],
    }),
    //新增unplugin-auto-import配置
    AutoImport({
      // targets to transform
      include: [
        /\.[tj]sx?$/, // .ts, .tsx, .js, .jsx
        /\.vue$/,
        /\.vue\?vue/, // .vue
        /\.md$/, // .md
      ],

      // global imports to register
      imports: [
        // presets
        "vue",
        "vue-router",
        // custom
        {
          "@vueuse/core": [
            // named imports
            "useMouse", // import { useMouse } from '@vueuse/core',
            // alias
            ["useFetch", "useMyFetch"], // import { useFetch as useMyFetch } from '@vueuse/core',
          ],
          axios: [
            // default imports
            ["default", "axios"], // import { default as axios } from 'axios',
          ],
          "[package-name]": [
            "[import-names]",
            // alias
            ["[from]", "[alias]"],
          ],
        },
      ],
      dirs: [
        // './hooks',
        // './composables' // only root modules
        // './composables/**', // all nested modules
        // ...
      ],
      dts: "./auto-imports.d.ts",
      vueTemplate: false,
      resolvers: [
        /* ... */
      ],
      eslintrc: {
        enabled: false, // Default `false`
        filepath: "./.eslintrc-auto-import.json", // Default `./.eslintrc-auto-import.json`
        globalsPropValue: true, // Default `true`, (true | false | 'readonly' | 'readable' | 'writable' | 'writeable')
      },
    }),
  ],
  resolve: {
    alias: {
      "@": fileURLToPath(new URL("./src", import.meta.url)),
    },
  },
});
```

### **注册全局message**

**app.config.globalProperties注册**

```ts
import { message } from "ant-design-vue";
import "ant-design-vue/es/message/style/css"; //vite只能用 ant-design-vue/es 而非 ant-design-vue/lib

const test = 111;
app.config.globalProperties.$message = message;
app.config.globalProperties.$test = test;
app.mount("#app");
```

**使用getCurrentInstance()**

```vue
<script setup lang="ts">
/**
 * getCurrentInstance代表上下文，即当前实例。ctx相当于Vue2的this, 但是需要特别注意的是ctx代替this只适用于开发阶段
 * 如果将项目打包放到生产服务器上运行，就会出错，ctx无法获取路由和全局挂载对象的。此问题的解决方案就是使用proxy替代ctx
 * ctx在开发环境也无效了
 */
const { proxy } = getCurrentInstance() as any;
let showMessage = () => {
  console.log(proxy.$test);
  proxy.$message.warn("message");
};
</script>

<template>
  <main>
    <a-button type="primary" @click="showMessage">Message</a-button>
  </main>
</template>

```

**注册`app.provide*`**

```ts
import { message } from "ant-design-vue";
import "ant-design-vue/es/message/style/css"; //vite只能用 ant-design-vue/es 而非 ant-design-vue/lib
const test = 111;

app.provide("global", {
  message,
  test,
});
app.mount("#app");
```

**使用inject**

```vue
<script setup lang="ts">
const global: any = inject("global");
let showMessage = () => {
  global.message.info("111");
  console.log(global.test);
};
</script>

<template>
  <main>
    <a-button type="primary" @click="showMessage">Message</a-button>
  </main>
</template>
```

### 日期格式化

```vue
<template>
  <a-config-provider :locale="locale">
    <div id="app">
      <router-view></router-view>
    </div>
  </a-config-provider>
</template>

<script>
import zhCN from 'ant-design-vue/lib/locale-provider/zh_CN'
export default {
  name: 'App',
  data () {
    return {
      locale: zhCN
    }
  },
  created () {

  }
}
</script>
```



# Vue查看源码

Vue Template Explorer

vue2地址路径：[https://template-explorer.vuejs.org/#](https://template-explorer.vuejs.org/)
vue3地址路径：[https://vue-next-template-explorer.netlify.app/#](https://vue-next-template-explorer.netlify.app/)

# Vue3使用

## 组件通信

### 获取子组件方法和属性

content.vue

```vue
<script setup lang="ts">
defineProps({
  title: {
    default: "",
  },
  data: Array,
});
const list = reactive<number[]>([4, 5, 6]);
const emit = defineEmits(["getlist"]);
const song = () => {
  emit("getlist", list);
};
const childFun = () => {
  console.log("我是子组件的方法");
};
//暴露子组件方法和属性
defineExpose({
  list,
  childFun,
});
</script>
<template>
  <div>我是内容区</div>
  <div>{{ title }}</div>
  <div>{{ data }}</div>
  <a-button type="primary" @click="song">微风吹动</a-button>
</template>

<style scoped lang="scss"></style>

```

homeView.vue

```vue
<script setup lang="ts">
import Menu from "@/components/Menu.vue";
import Header from "@/components/Header.vue";
import Content from "@/components/Content.vue";
const Proxy = getCurrentInstance() as any;
const data = reactive<number[]>([1, 2, 3, 4]);
const getList = (list: number[]) => {
  console.log(111, list);
  console.log(Proxy);
  console.log(Proxy.ctx);
};

const content = ref();
const chlidChange = () => {
  //调用子组件的方法1
  content.value.childFun();
  //调用子组件方法2
  Proxy.ctx.$refs.content.childFun();
  //获取子组件属性1：
  console.log(222, content.value.list);
  //获取子组件属性2：
  console.log(333, Proxy.ctx.$refs.content.list);
};
</script>
<template>
  <Header />
  <Menu />
  <Content
    :data="data"
    title="我是父的title"
    @getlist="getList"
    ref="content"
  />
  <div>
    <a-button @click="chlidChange">调用子方法</a-button>
  </div>
</template>
<style scoped lang="scss"></style>

```

