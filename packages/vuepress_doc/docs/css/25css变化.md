# 变化

## transform变化属性

- 一个变化函数：`transform:变化函数();`
- 多个变化函数:`transform:变化函数1() 变化函数2() ……;`

## translate()位移函数（2D）

- `transform:translate()`在2d变换中位移可以有X轴和Y轴的位移方向
- 参数可以使用长度单位，百分比对应的是自己的宽度和高度，正直或者负值均可。
  - `transform: translateX(x);` 沿X轴方向平移 正值左移 负值右移
  - `transform: translateY(y);` 沿Y轴方向平移 正值下移 负值上移
  - `transform: translate(x, y);` 沿X轴和Y轴同时平移
- 注意：位移和固定定为不同，它并没有脱离文档流，也不会影响其他元素的布局

```css
.box{height:300px;background-color:yellowgreen;position:relative;}.box div{width:200px;height:100px;background-color:red;position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);}
```

## rotate()旋转函数（2D）

- `transform:rotate()`函数在2d变换中旋转只能以Z轴进行旋转，所以`rotate()`函数默认为Z轴旋转函数。
- 参数为旋转角度，deg单位为旋转角度。角度可以为正值或负值。
- 旋转中心点，是元素最中心的点

```css
    div {      width: 100px;      height: 100px;      color: #fff;      font-size: 18px;      text-align: center;      transition: 1s;    }    div:nth-child(1) {      background-color: red;    }    div:nth-child(2) {      background-color: green;    }    div:nth-child(1):hover {      transform: rotate(60deg);    }    div:nth-child(2):hover {      transform: rotate(-90deg);    }
```

## scale()缩放函数

- `transform:scale()`缩放函数中的参数是以倍数为基础的，1代表当前大小
- 1以上的“正数”为当前大小的倍数。
- 1以下 0以上的“正数”为缩小的倍数。
- 0倍为消失
- 当参数值为负值的时候，元素进行镜面翻转，同样倍数会起作用

```
    div {      width: 100px;      height: 100px;      color: #fff;      text-align: center;      line-height: 100px;      transition: 1s;    }    div:nth-child(1) {      background-color: red;    }    div:nth-child(2) {      background-color: green;    }    div:nth-child(3) {      background-color: blue;    }    div:nth-child(4) {      background-color: pink;    }    div:nth-child(5) {      background-color: seagreen;    }    div:nth-child(6) {      background-color: purple;    }    div:nth-child(7) {      background-color: orangered;    }    div:nth-child(1):hover {      transform: scale(2);    }    div:nth-child(2):hover {      transform: scale(0.3);    }    div:nth-child(3):hover {      transform: scaleX(0.3);    }    div:nth-child(4):hover {      transform: scaleY(2);    }    div:nth-child(5):hover {      transform: scaleX(-1);    }    div:nth-child(6):hover {      transform: scaleY(-1);    }    div:nth-child(7):hover {      transform: scale(-2);    }
```

## skew()倾斜扭曲函数

- `transform:skew()`在2d变换中倾斜可以有X轴和Y轴的倾斜角度
- 填写旋转角度，`deg`单位为旋转角度，角度可以为正值或负值。
- `skew()`默认为X轴倾斜函数

```
 div {      width: 100px;      height: 100px;      color: #fff;      font-size: 18px;      text-align: center;      transition: 1s;    }    div:nth-child(1) {      background-color: red;    }    div:nth-child(2) {      background-color: green;    }    div:nth-child(3) {      background-color: blue;    }    div:nth-child(4) {      background-color: pink;    }    div:nth-child(5) {      background-color: seagreen;    }    div:nth-child(1):hover {      transform: skewX(45deg);    }    div:nth-child(2):hover {      transform: skewX(-45deg);    }    div:nth-child(3):hover {      transform: skewY(45deg);    }    div:nth-child(4):hover {      transform: skewY(-45deg);    }    div:nth-child(5):hover {      transform: skew(45deg);    }
```

## 变换函数的执行顺序

当变换属性需要叠加使用时，不可以生明多个`transform`属性，而是需要把所有要使用的变换函数添加在一个`transform`属性中，用空格分隔。但存在前后顺序问题。

## 基点

- `transform-origin` 属性是可以改变元素变化时的原点
- 在变化中，任何元素都有一个中心原点。默认情况下，元素的中心原点位于x轴和y轴的50%处。
- transform-origin属性取值有两种：一种是“长度值”；另外一种是“关键字”。
- 当取值为长度值时，单位可以为px、em和百分比等。

## 3D变化效果

### 26.8.1 透视 

- `perspective`属性定义透视距离，距离为长度单位
- 模拟人眼睛到3D变化元素之间的距离
- 透视距离只能定义在3D变化的父元素上

### 旋转函数x轴和y轴

- `transform:rotateX(deg);`x轴旋转
- `transform:rotateY(deg);`y轴旋转

```css
  .box {      width: 600px;      margin: 100px auto;      height: 400px;      /* 父级给透视,距离越小感觉离自己越近 */      perspective: 200px;    }    .box > div {      width: 200px;      height: 200px;      font-size: 50px;      color: #fff;      text-align: center;      float: left;      margin: 50px ;    }    .x {      background-color: red;      transform: rotateX(60deg);    }    .y {      background-color: blue;      transform: rotateY(60deg);    }
```

### rotate3d()函数

- transform:rotate3d(x轴矢量,y轴矢量,z轴矢量,角度);前三个值，设置的是矢量的方向，最后一个是 角度deg方向，最后一个是 角度deg
- 0是不参与旋转的轴
- xyz可以为数值

```css
   .box {      width: 200px;      margin: 100px auto;      height: 400px;      /* 父级给透视,距离越小感觉离自己越近 */      perspective: 200px;    }    .box > div {      width: 200px;      height: 200px;      font-size: 50px;      color: #fff;      text-align: center;      float: left;      background-color: red;      transform: rotate3d(1,0,1,60deg);    }
```
