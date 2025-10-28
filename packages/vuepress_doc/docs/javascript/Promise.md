# Promise理解

## 抽象表达

- Promise是JS中进行异步编程的新的解决方案(旧的方式==>纯回调形式)

## 具体表达

- 从语法上讲：Promise是一个构造函数
- 从功能上讲：Promise对象用来封装一个异步操作并可以获取其结果

# Promise状态

- pending状态：未确定的
- resolved状态：成功的
- rejected状态：失败的

- 说明：
  - 只有2个状态resolved和rejected状态，且一个promise对象只能改变一次
  - 无论成功还是失败，都会有一个结果数据
  - 成功的结果数据一般成为value，失败的结果数据一般成为reason

# Promise基本使用

```javascript
<script>
      //1.创建一个新的promise对象
      const p = new Promise((resolve, reject) => {
        //执行器函数
        //2.执行异步操作
        setTimeout(() => {
          const time = Date.now();
          if (time % 2 == 0) {
            resolve("成功的数据,time=" + time);
          } else {
            reject("失败的数据，time=" + time);
          }
        }, 1000);
      });
      p.then(
         //onResolved回调
        (value) => console.log("成功的回调", value),
          //onRejected回调
        (reason) => console.log("失败的回调", reason)
      );
</script>
```

优点：

- 与传统指定回调函数形式更灵活

  - 传统回调函数必须在启动异步任务前指定
  - promise：启动异步任务=>返回promise对象=>给promise绑定回调函数(可以在异步函数启动后在指定回调函数也可以得到结果)

- 支持链式调用，可以解决回调地狱问题

  - 函数嵌套调用，不便于阅读和排错

  - promise可以搭配async/await终极解决方案

# Promise-API

- [官方文档](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/Promise)

## new Promise()

```javascript
Promise（excutor）{}
excutor函数：同步执行（resolve，reject）=>{}
resolve函数：内部定义成功时我们调用的函数value=>{}reject函数：内部定义失败时我们调用的函数reason=>{}
```

- 说明：excutor会在Promise内部立即同步回调，异步操作在执行器中执行

## Promise.prototype.then()

```javascript
Promise.prototype.then方法：（onResolved，onRejected）=>{}
onResolved函数：成功的回调函数（value）=>{}
onRejected函数：失败的回调函数（reason）=>{}
```

- 说明：指定用于得到成功value的成功回调和用于得到失败reason的失败回调返回一个新的promise对象.

## Promise.prototype.catch()

```javascript
Promise.prototype.catch方法：（onRejected）=>{}
onRejected函数：失败的回调函数（reason）=>{}
```

- 说明：then（）的语法糖，相当于：then（undefined，onRejected）

## Promise.resolve()

```javascript
Promise.resolve方法：（value）=>{}
value：成功的数据或promise对象
```

- 说明：返回一个成功/失败的promise对象

## Promise.reject()

```javascript
Promise.reject方法：（reason）=>{}
reason：失败的原因
```

- 说明：返回一个失败的promise对象

## Promise.all()

```javascript
Promise.all方法：（promises）=>{}
promises：包含n个promise的数组
```

- 说明：返回一个新的promise，只有所有的promise都成功才成功，只要有一个失败了就直接失败

## Promise.race()

```javascript
Promise.race方法：（promises）=>{}
promises：包含n个promise的数组
```

- 说明：返回一个新的promise，第一个完成的promise的结果状态就是最终的结果状态

# Promise注意

## 如何改变Promise的状态

- resolve(value)：如果当前是pending就会编程resolved
- rejected(reason)：如果当前是pending就会编程rejected
- 抛出异常：如果当前是pending就会编程rejected

```javascript
<script>
      const p = new Promise((resolve, reject) => {
        // resolve(1); //成功状态
        // reject(2); //失败状态
        // throw new Error("出错了"); //抛出异常，promise变为rejected状态，reason为抛出的error，也可以使js报错抛出
        throw 3; //抛出异常 ,promise变为rejected失败状态，resaon为抛出的3
          // 以上如果不写，会执行最开始的一个，因为一个promise的状态只能改变一次
      });
      p.then(
        (value) => {
          console.log(value);
        },
        (reason) => {
          console.log(reason);
        }
      );
</script>
```

## Promise指定多个成功/失败回调

```javascript
<script>
      const p = new Promise((resolve, reject) => {
        // throw new Error("出错了"); //抛出异常，promise变为rejected状态，reason为抛出的error，也可以使js报错抛出
        throw 3; //抛出异常 ,promise变为rejected失败状态，resaon为抛出的3
      });
      p.catch((reason)=>{
          console.log("第一个",reason);
      })
      p.catch((reason)=>{
          console.log("第二个",reason);
      })
	//第一个 3 第二个 3
</script>
```

# 自定义Promise



# async与await

[async官方文档](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/AsyncFunction)

[await官方文档](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Operators/await)

## async函数

- 函数的返回值为promise对象
- promise对象的结果由async函数执行的返回值决定

## await表达式

- await右侧的表达式一般为promise对象，但也可以是其它的值
- 如果表达式是promise对象，await返回的是promise成功的值
- 如果表达式是其它值，直接将此值作为await的返回值

> 注意：
>
> - await必须写在async函数中，但async函数中可以没有await
> - 如果await的promise失败了，就会抛出异常，需要通过try...catch来捕获处理

