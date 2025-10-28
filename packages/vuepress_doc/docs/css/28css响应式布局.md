# 响应式布局

## 多终端开发

## 响应式布局的产生

意在实现不同屏幕分辨率的终端上浏览网页的不同展示方式。通过响应式设计能使网站在多种终端上有更好的浏览阅读体验。

- 响应式也叫自适应网页，可以根据“浏览设备”的不同改变布局样式和文本及图片的效果。
- 同时要考虑，设备的屏幕横置等因素。

## 视口的设置

视口（viewport）可以理解为浏览器窗口，不包含浏览器的内容。使用视口约束浏览器大小，让内容区域完全展示在用户面前。

响应式和移动端页面必须设置视口，pc看不出效果 `<meta name="viewport" content="属性名=属性值">`视口的设置通过content属性设置需要的值，如果content后面有多个属性，则属性与属性之间用英文逗号隔开

```
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=0>
```

- width=device-width 视口宽度为设备宽度（device设备）
- initial-scale=1.0 初始化视口不缩放
- maximum-scale=1.0 最大是缩放倍率（不缩放）
- user-scalable=0 用户不能缩放
- 简写方式`<meta name="viewport" content="width=device-width, initial-scale=1.0">`

## 注意事项

【逐条讲解】以下注意事项

- 多用流式布局（文档流+浮动）和弹性布局，少用定位
- 文本，图片，尺寸尽量写相对单位，少用绝对单位
- 复杂页面不适和使用适应响应式

## 媒体查询

- media媒体类型，浏览网页的设备
  - screen：pc/pad/phone
  - TV
  - print： 打印机，部分手表，冰箱的显示屏等
  - all： 所有设别
- 屏幕尺寸（从bootstrap中遍历出来的，min-width）
  - 超小屏幕 (max-width:576px) 如苹果4，苹果5
  - 小屏幕 (min-width: 576px) and (max-width: 768px) 如大部分手机
  - 中屏幕 (min-width: 768px) and (max-width: 992px) 如pad
  - 大屏幕 (min-width: 992px) and (max-width: 1200px) 如中屏电脑
  - 超大屏幕 (min-width: 1200px) 如：大屏幕电脑

根据以上的屏幕尺寸，改变body的颜色

```
/* 注意空格 注意and */
@media screen and (min-width: 576px) and (max-width: 768px) {
  body {background-color: red;}
}
```

总结语法：“

```
@media 媒体类型 and 尺寸范围 {
  样式列表1
  样式列表2
  样式列表n
  样式列表……
}
```

## Viewport Width和Viewport Height

### vw和vh

- vw（Viewport Width）、
- vh(Viewport Height)是基于视图窗口的单位。 
- “视区”所指为浏览器内部的可视区域大小，不包含任务栏标题栏以及底部工具栏的浏览器区域大小。 
- vw:1vw 等于视口宽度的1% 
- vh:1vh 等于视口高度的1% ####

### 兼容性 

- chrome 20 - firefox 19 
- IE 9.0 - opera 20.0 - safari 6.0

## 优势 

- %是相对于父元素的大小设定的比率， vw、 vh 是视窗大小决定的。 
- vw、 vh 优势在于能够直接获取高度，而用 % 在没有设置 body 高度的情况下，是无法正确获得可视区域的高度的。

元素会根据视口的大小设定宽高,切换手机型号

```css
*{
  margin:0;padding:0;
}
HTML,body{
  width:100%;
}
.wai{
  width:50vw;
  height:90vh;
  background-color:red;
}
.nei{
  width:60vw;
  height:50vh;
  background-color:blue;
}
```

切换手机型号看大小,写一个标题看是否换行影响布局

```css
.px{
  font-size:20px;
	background-color:yellow;
}
.vw{
	font-size:5vw;
	background-color:violet;
}
```

