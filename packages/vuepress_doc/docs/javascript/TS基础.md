## TS安装

安装Node.js

使用npm全局安装typescript

查看ts版本:`tsc -v`

**命令行执行:`npm install -g typescript`**

编译ts文件:`tsc xxx.ts`

## 类型申明

1.先申明,后赋值

```tsx
let a:number;
a=10
```

2.申明赋值同时进行

```tsx
let c = false//ts自动对变量进行类型检测
c = true
```

3.函数赋值

```tsc
function sum(a:number,b:number):number{ //申明返回值是number
    return a+b
}
sum(123,456)//正确写法
sum(123,"345",456)//多写和第二个参数会报错提示
```

## 类型

1.number boolean string 字面量

```tsx
let  b:"male"|"female"
b="male"
b="female"
b="hello" //报错,可以通过|,只能在字面里选择

let j:{name:string} & {age:number}
j={name:"孙悟空",age:18} //对象必须为name字符串和age数字,否则报错
```

2.any类型

```tsx
let d; //隐式any
let d:any;//显示any
d = 10;
d = 'hello';
d = true ;
```

3.unknown 

表示未知类型,不像any赋值别人也会影响别人

Unkown 实际上就是一个类型安全的any,不能直接赋值给其他变量

```tsx
let e:unknown
let s:string
e="hello"
// 类型检查不然e是unknown类型,不能赋值给s,s是string类型
if(typeof e==="string"){
    s=e
}
```

4.类型断言

```tsx
let e:unknown
let s:string
e="hello"
//断言处理
s = e as string
s = <string>e;
```

5.void和never

```tsx
function fn():void{
    //返回空,没有返回值
}
function fn2():never{//永远都没有返回值
    throw new Error("报错了!")
}
```

6.object

```tsx
let a:object//表示一个对象,一般不常用
a=function(){}

//1.{}用来指定对象中可以包含那些属性,?表示此属性可有可无
let b:{name:string,age?:number}
b={name:"孙悟空",age:10}
b={name:"猪八戒"}

//2.[propName:string]:any 表示任意类型属性
let c:{name:string,[propName:string]:any}
c={name:"猪八戒",age:18}


/**
 * 设置函数结构的类型声明:
 *  语法:(形参:类型,形参:类型...)=>返回值
 */
let d:(a:number,b:number)=>number

d=function(n1,n2){
    return n1+n2
}
```

7.array

```tsx
//string[] 表示字符串数组
let e:string[]
e=["1","2",3]//错误
e=["hello","world"]
```

8.tuple

元组,固定长度的数值

```tsx
let h:[string,string]
h=["hello","world"] //正确
h=["hello","world",123] //错误
```

9.enum

枚举:

```tsx
enum Gender{
    Male=0,
    Female=1
}
let i:{name:string,gender:Gender}
i={
    name:"孙悟空",
    gender:Gender.Male
}
console.log(i.gender===Gender.Male)
```

10.类型的别名

```tsx
type myType=1|2|3|4|5
let k:myType
let l:myType
let m:myType
k=6 //报错:不能将类型“6”分配给类型“myType”。
```

## 编译选项

### 编译单个文件

加上-w编译器会自动开始监视文件,时时编译

命令:`tsc xxx.ts -w`

### 编译文件夹

1.文件夹下增加文件`tsconfig.json`,文件内容可以为空对象

```
{
  /*
    tsconfig.json是ts编译器的配置文件,ts编译器可以根据长的信息来对代码进行编译
        "include" 用来指定哪些ts文件需要被编译
    */
  "include": ["./src/**/*"],
  "exclude": ["./src/hello/**/*"],
  "extends": "./config.json"
}
```

2.运行命令:`tsc`

### 编译器的选项

```tsx
{
  "compilerOptions": {
    //target 用来指定ts被编译的ES版本,可以用的'es3', 'es5', 'es6', 'es2015', 'es2016', 'es2017', 'es2018', 'es2019', 'es2020', 'es2021', 'es2022', 'esnext'
    "target": "ES5",
    //moduler 指定要使用的模块化的规划,打包时用的 ,可用的'none', 'commonjs', 'amd', 'system', 'umd', 'es6', 'es2015', 'es2020', 'es2022', 'esnext', 'node16', 'nodenext'
    "module": "system",
    /*lib 指定项目中要使用的库
    'es5', 'es6', 'es2015', 'es7', 'es2016', 'es2017', 'es2018', 'es2019', 'es2020', 'es2021', 'es2022', 'esnext', 'dom', 'dom.iterable', 'webworker', 'webworker.importscripts', 'webworker.iterable', 'scripthost', 'es2015.core', 'es2015.collection', 'es2015.generator', 'es2015.iterable', 'es2015.promise', 'es2015.proxy', 'es2015.reflect', 'es2015.symbol', 'es2015.symbol.wellknown', 'es2016.array.include', 'es2017.object', 'es2017.sharedmemory', 'es2017.string', 'es2017.intl', 'es2017.typedarrays', 'es2018.asyncgenerator', 'es2018.asynciterable', 'es2018.intl', 'es2018.promise', 'es2018.regexp', 'es2019.array', 'es2019.object', 'es2019.string', 'es2019.symbol', 'es2020.bigint', 'es2020.date', 'es2020.promise', 'es2020.sharedmemory', 'es2020.string', 'es2020.symbol.wellknown', 'es2020.intl', 'es2020.number', 'es2021.promise', 'es2021.string', 'es2021.weakref', 'es2021.intl', 'es2022.array', 'es2022.error', 'es2022.intl', 'es2022.object', 'es2022.string', 'esnext.array', 'esnext.symbol', 'esnext.asynciterable', 'esnext.intl', 'esnext.bigint', 'esnext.string', 'esnext.promise', 'esnext.weakref'
    */
    // "lib": [],
    "outDir": "./dist", //用来指定编译后文件说在胡目录
    // "outFile": "./dist/index.js",//用来合并代码的文件名
    "allowJs": false, //是否对js文件进行编译,默认为false
    "checkJs": false, //是否检查js代码是否复核语法规范,默认为false
    "removeComments": true, //是否移出注释
    "noEmit": true, //不设置编译后的文件,默认为false
    "noEmitOnError": true //当有错误时不编译,默认为false
  }
}

```

### 编译语法检查选项

```tsx
{    
  "compilerOptions": {"strict":false,//严格检查的总开关,默认false,开发常用设置true,需要的单独取消
	"alwaysStrick":false,//编译时是否使用严格模式,默认为false
   "noImplicitAny":true,//隐式的any类型检查,默认为false
   "noImplicitThis":true,//不允许不明确的this,默认为false
   "strictNullChecks":true,//严格的检查空格,默认为false
}
```

## webpack配置

1.初始化项目配置文件:`npm init -y`

2.安装配置模块

- `webpack` 
- `webpack-cli` 
- `typescript` 
- `ts-loader`  打包ts用的loader
- `html-webpack-plugin` 自动创建html,引入打包后的文件
- `webpack-dev-server` 开发服务器
- `clean-webpack-plugin` 清除之前打包好的文件,在写入打包后的文件
- `bable`安装,需要安装以下4个库,对js进行转义,让代码有更好的兼容性
  - `@babel/core @babel/preset-env babel-loader core-js` 

3.添加ts配置文件`tsconfig.json`

```json
{
  "compilerOptions": {
    "module": "ES2015",
    "target": "ES2015",
    "strict": true
  }
}
```

4.添加打包根目录,项目下增加`src`目录,目录下准备好`index.ts`文件模板`index.html`文件

5.配置打包命令

```json
{
  "name": "part3",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1",
    "dev": "webpack serve --open --mode development",
    "build": "webpack --mode production"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "devDependencies": {
    "html-webpack-plugin": "^5.5.0",
    "ts-loader": "^9.3.0",
    "typescript": "^4.7.3",
    "webpack": "^5.73.0",
    "webpack-cli": "^4.10.0",
    "webpack-dev-server": "^4.9.2"
  }
}

```

6.根目录添加打包配置文件:`webpack.config.js`

```js
const path = require("path");
const HTMLWebpackPlugin = require("html-webpack-plugin");
//CleanWebpackPlugin是分别暴露
const { CleanWebpackPlugin } = require("clean-webpack-plugin");
//webpack中的所有的配置信息都应该写在module.exports中
module.exports = {
  //指定入口文件
  entry: "./src/index.ts",

  //指定 打包文件所在目录
  output: {
    //指定打包的目录
    path: path.resolve(__dirname, "dist"),
    //打包后文件的文件
    filename: "bundle.js",
  },
  mode: "development", // 设置mode
  //指定webpack打包时要使用的模块
  module: {
    //指定要加载的规则
    rules: [
      {
        //test指定的是求偶遇生效的文件
        test: /\.ts$/,
        //要使用的loader
        use: "ts-loader",
        //要排除的文件
        exclude: /node-modules/,
      },
    ],
  },
  //配置webpack插件,生成的html有固定内容和设置可以用optios配置,传入一个对象
  plugins: [
    new HTMLWebpackPlugin({
      template: path.join(__dirname, "./src/index.html"), // 指定模板文件路径
      filename: "index.html", // 设置生成的内存页面的名称
    }),
    new CleanWebpackPlugin(),
  ],
  //用来设置引用模块的支持,如果 不设置.ts会在引入ts模块时候报错
  resolve: {
    extensions: [".ts", ".js"],
  },
};

```

