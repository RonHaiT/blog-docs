# 文本格式化

## 字体属性

### 字体大小

- `font-size: 30px;`字体号属性
- 取值，如px、pt、em、rem、vw等等，不允许负值像素，尽量不出现小数。
  - px像素
  - pt磅
  - em父级元素的倍数
  - rem根标签的倍数
  - vw视窗尺寸

### 字体系列

- `font-family`属性设置所需要的字体
- 一个单词的可以之际使用，多个单词组成词组的用引号括起来，中文尽量用引号括起来
- 多个字体列表按照顺序从前往后查找执行

```css
div { /* 一个单词的 */font-family: chiller; /* 多个单词建议用引号 */font-family: "Goudy Stout"; /* 中文 */font-family: "华文彩云";}
```

### 字体字重

- `font-weight`字体的字重，字的粗细
- 于 1 和 1000 之间的数字类型值，必须要是100的倍数。
- 常用关键词：normal（400 默认）、bold（700）
- 浏览器不同展现效果不同，需要注意

### 字体样式

- `font-style`字体样式属性
- `font-style: normal;` 默认正常
- `font-style: italic;` 斜体

### 小型大写字母

- `font-variant: small-caps;`
- 英文字母变为大写

### 字体的简写方式

- `font:italic small-caps 400 40px chiller;`
- 顺序：字体样式 小型大写 字重 字号 字体系列

## 文本属性

### 字体颜色

- `color`：颜色的色值
- 取值:英文，十六进制，rgba(),hsl()等

### 文本的水平对齐方式

- `text-align`针对块级元素中的内联元素
- 取值
  - `left`默认,左对齐
  - `center`居中对齐
  - `right`右对齐
  - `justify`两端对齐

### 文本的行高

- `line-height`属性可以设置文本的行间距
- 文本的行高包括文字上下间距+文本高度，文本居中上下行间距相等
- 使行间距等于元素高度，则“单行文本”垂直显示在元素中
- 取值可以使用px,em等单位,或者无单位的倍数如1，1.5，2

### 文本的线条修饰

- `text-decoration: none;`无线条
- `text-decoration: underline;`下划线
- `text-decoration: overline;`上划线
- `text-decoration: line-through;` 删除线

### 首行缩进

- `text-indent`指定块容器中第一行文本的缩进
- `text-indent:2em`两倍的字体大小,相当于空两格

### 文字阴影

- `text-shadow`为文字添加阴影。
- 可以添加多个阴影，阴影值之间用逗号隔开。
- 参数：
  - 第一个值和第二个值代表： x轴上的偏移量 和y轴上的偏移量,长度单位，可以为负值。
  - 第三个值代表：模糊半径的大小（羽化）。【可选】
  - 第四个值代表：颜色值。【可选】