## Day1

### RegExp对象

#### 标准写法

```javascript
let  变量=new RegExp('正则表达示,'ig') # i忽略大小写,全局查找 
```

#### 简写

```javascript
/正则内容/ig
```

只能用于简单固定的内容匹配



### function三种方式

#### 申明操作

var和申明的函数会被hoist声明提前,打乱了正常程序执行顺序

#### 赋值操作

也会被提前,但是提前的是变量名,函数体会留在原地,不会打乱执行顺序

#### new操作

var 函数名=new Function(){}

### overload重载

### clousure闭包

### scope作用域

