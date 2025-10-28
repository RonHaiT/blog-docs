# ES6

## let

### 作用

申明变量

### 变量不能重复申明

```javascript
let start = "haha";
let start = "hehe";
console.log(start);
//报错，提示：Uncaught SyntaxError: Identifier 'start' has already been declared
```

### 块级作用域

```javascript
{
  let arr=[1,2,3,4,5]
  console.log(arr)
}
console.log(arr)
//Uncaught ReferenceError: arr is not defined
```

### 不存在变量提升

```javascript
let arr1=[1,2,3,4,5]
console.log(arr1)//[1, 2, 3, 4, 5]
console.log(arr2)
let arr2=["11","22","33"]
//Uncaught ReferenceError: Cannot access 'arr2' before initialization
```

### 不影响作用域链

```javascript
{
  let school="pythl"
  function fn(){
    console.log(school)
  }
  fn()
}
//pythl
let school="隆海"
{
  function fn(){
    console.log(school)
  }
  fn()
}//隆海
```

### 示例

```javascript
<style>
  div {
    width: 200px;
    height: 60px;
    border: 1px solid saddlebrown;
    float: left;
    text-align: center;
    line-height: 60px;
  }
</style>
<body>
    <div>11</div>
    <div>22</div>
    <div>33</div>
    <script>
      let divs = document.getElementsByTagName("div");
      for (let i = 0; i < divs.length; i++) {
        divs[i].onclick = function () {
          if (divs[i].style.background == "pink") {
            divs[i].style.background = "";
          } else {
            divs[i].style.background = "pink";
          }
        };
      }
    </script>
</body>
```

## const

### 作用

申明常量

### 一定要赋值

### 一般常量使用大写

### 常量的值不能修改

### 块级作用域

### 对于数组和对象的元素修改，不算做对常量的修改

## 解构赋值

### 数组的解构

### 对象的解构

