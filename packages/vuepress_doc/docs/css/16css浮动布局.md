# 浮动布局

## CSS流和定位机制

### 默认文档流

- 内联元素，从左向右排列
- 块级元素，从上向下排列

### CSS的定位机制

- 正常的文档流
- float 浮动
- postion 定位

### 脱离文档流

文档一旦脱离文档流，不受文档流的布局约束了，在算其父元素的高度时，就不包括其自身了

## 浮动

### 浮动的属性

- 元素浮动，会使其脱离文档流，导致父元素对其失去包裹能力
- `float：none`默认不浮动
- `float：left`左浮动
- `float：right`有浮动

###  浮动的结果

- 当元素左浮动或右浮动，该元素脱离文档流不再撑起父元素
- 浮动元素不再自占一行
- 在元素浮动的“当前行”向左或向右对齐

### 浮动过程：

- 脱离文档流不再撑起父元素
- 不再自占一行
- 在元素浮动的“当前行”向左或向右对齐

### 浮动特点

- 元素浮动，脱离文档流，元素不沾页面空间，后续元素上前补位
- 元素浮动后，会按照浮动属性停在父元素的左侧或右侧，如果前面有浮动元素就跟在其后面
- 多个元素浮动，父元素放不下会折行
- 一个内联元素浮动，会变成块级元素
- 文本、内联元素、行内块，不会被浮动元素压住，会形成环绕

## 清楚浮动

清除浮动并不是去除浮动，而是将浮动带来的负面效果解决掉。因为浮动会产生高度坍塌

### 利用高度解决

给父元素高度，弊端是未必知道子元素的高度

```
.baba {  
  height:100px;
}
.erzi {  
  width:100px;  
  height:100px;  
  float:left;
}
```

### 父元素也浮动

父元素浮动，会影响父元素的兄弟元素

```
.baba {  
	float:left;
}
.erzi {  
  width:100px;  
  height:100px;  
  float:left;
}
```

### 父元素溢出隐藏

overflow：hidden/auto，父元素中的子元素可能会被隐藏

```
.baba {  
	overflow：hidden;
}.erzi {  
	width:100px;  height:100px;  float:left;
}
```

### 增加一个clear：both的子元素

clear属性四个值：none，left清除左侧浮动，right清除右侧浮动，both清除两侧浮动。使用这个方法需要一个单独的没有浮动的元素做这件事,但弊端是多一个标签

```
<div class="baba">  
  <div class="erzi1"></div>  
  <div style="clear: left;"></div>  
  <div class="erzi2"></div>  
  <div style="clear: both;"></div>  
  <div class="erzi3"></div>  
  <div class="erzi4"></div>
</div>
```

```
.baba > .erzi5{
width:0;  height:0;clear:both;  float:none;
}
<div class="baba">  
  <div class="erzi1"></div>  
  <div class="erzi2"></div>  
  <div class="erzi3"></div>  
  <div class="erzi4"></div>  
  <div class="erzi5"></div>
</div>
```

### 用伪元素解决

给父元素增加一个在尾部的伪元素，content:“\200B”;这个参数，Unicode字符里有一个“零宽度空格”

```
.clearFloat:after {
	content:"\\200B";display:block;height:0;clear:both;
}
.clearFloat {*zoom:1;}/*IE/7/6*/
```

## 浮动流布局

### 封装自己的reset.CSS

```css
/*简单的 CSS reset */
*{
  margin: 0;
  padding: 0;
}
a {
  text-decoration: none;
ul {
  list-style: none;
}
/* 清除浮动 */
.clearFloat:after {
    content: '\200B';
    display: block;
    height: 0;
    clear: both;
 }
.clearFloat {
  *zoom: 1;
  }
.center {
    width: 1000px;
    margin: 0 auto;
  }
```

