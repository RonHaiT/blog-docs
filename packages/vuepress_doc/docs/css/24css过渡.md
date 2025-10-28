# 过渡

### 25.1 过渡属性的名称

- 需要设置过渡的属性名`transition-property:属性` 如：`transition-property:width;`
- 当过渡多个样式的时候可以写all，如：`transition-property:all;`

### 25.2 过渡需要都时间

- 过渡样式的时间`transition-duration`,如：`transition-duration: 1s;`
- 过渡的时间直接是以秒s或者ms为单位，默认0s

### 25.3 过渡的方式

- 过渡方式看一个网址`http://www.CSS3beziercurve.net/`
- `transition-timing-function`过渡方式

```css
div{transition-property:all;transition-duration: 1s;/*默认值，先慢再快最后慢*/transition-timing-function:ease;/*先慢，后越来越快*/transition-timing-function:ease-in;/*速度在开始和结束时都很慢,中间不加速*/transition-timing-function:ease-in-out;/*先快，后越来越慢*/transition-timing-function:ease-out;/*匀速*/transition-timing-function:linear;}body:hover div{left:400px;}
```

### 25.4 过渡的延迟时间

- `transition-duration:2s;`延迟过渡时间
- 在过渡效果开始作用之前需要等待的时间，值以秒（s）或毫秒（ms）为单位。
- 取值为正时会延迟一段时间来响应过渡效果；取值为负时会导致过渡立即开始。

### 25.5 简化写法

- 顺序是transition：过渡时间 延迟时间 过渡方式 过渡样式
- 注意顺序不能改变（可以改变看效果）
- 最简写法：transition：过渡时间

```css
div {transition: 1s 2s linear all;}
```

### 25.6 多重样式过渡

- 使用`transition`进行多个样式并且不同时过渡样式时，每一个不同时间的过渡样式需要用逗号分隔。
- `transition:执行时间 方式 样式1,执行时间 延迟时间 样式2;`

```css
div{width:100px;height:100px;position:relative;background-color:red;left:0;/* 注意第二个的延迟时间 */transition:1s linear background-color,1s 1s left;}body:hover div{left:400px;background-color:blue;}
```
