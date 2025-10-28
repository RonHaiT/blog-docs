# 渐变

## 线性渐变

### 颜色和角度

- `background-image: linear-gradient(color1,color2,……);`渐变最少两个颜色，才能体现出颜色的变化
- `linear-gradient()`渐变颜色的参数用逗号分开，可以写多种颜色表达方式
- 渐变的方向，按照参数顺序依次向下，可以在颜色前加入角度或关键字控制渐变方向
  - `90deg` 角度
  - to 终点 关键词，就是终点在哪个位置，top，left，right，bottom，记得加空格 （不建议使用）

### 渐变的比例

- `background-image：`

  `linear-gradient`(方向，颜色1 起始值 结束值，颜色2 起始值 结束值，颜色n 起始值 结束值……)

```css
	.d1 {  background-image: linear-gradient(90deg, green 0 200px, yellow 200px 400px, red 400px 600px);}
```

## 径向渐变

### 渐变方向和范围

- `background-image: radial-gradient(color1,color2,……);`
- background-image：radial-gradient(颜色1 起始值 结束值，颜色2 起始值 结束值，颜色n 起始值 结束值……)

### 半径

- `background-image: radial-gradient(半径,颜色1,颜色4,颜色3);`

- `background-image: radial-gradient(x轴半径 y轴半径,颜色1,颜色4,颜色3);`

- 半径只传入一个参数，则表示该渐变形状为圆

- 半径可以是px或%，使用px不会因为半径的变化而变化

- 颜色范围用的百分比,半径变化，百分比参照半径

- 注意，低版本浏览器范围有兼容问题，只能写以一个值

- ```css
  .d1 {  background-image: radial-gradient(red,yellow);}.d2 {  background-image: radial-gradient(rgb(48, 63, 199),rgb(19, 194, 179),rgb(0, 255, 0));}.d3 {  background-image: radial-gradient(red 0% 30%,yellow 30% 60%,green 60% 100%);}
  ```

### 圆心起点

- `background-image: radial-gradient(x轴半径 y轴半径 at x轴圆心 y轴圆心,颜色1 起始值 结束值，颜色2 起始值 结束值……)`

- 取值可使用px，% 或者关键词：`left/top/bottom/right`

- ```css
  .d1{  background-image: radial-gradient(50px at left top,yellow 0 50px,#222 100px);}.d2{  background-image: radial-gradient(50px at 20% 30%,yellow 0 50px,#222 100px);}
  ```

## 重复的渐变

- `background-image: repeating-linear-gradient()` 重复的线性渐变

- `background-image: repeating-radial-gradient()` 重复的径向渐变

- 注意：当半径过小，页面分辨率显示效果会怪异

- 低版本浏览器重复渐变不会显示效果

- ```css
  .d1{  background-image: repeating-linear-gradient(red 0 2px, yellow 4px 6px, green 8px 10px);}.d2{  background-image: repeating-radial-gradient(red 0 2%, yellow 2% 4%, green 4% 6%);}
  ```

## 对渐变的兼容

### 浏览器私有前缀

- `webkit-` 浏览器：chrome/safari/edge
- `moz-` 浏览器：firefox
- `o-` 浏览器：opera
- `ms-` 浏览器：IE

### 渐变的方向

- 不写私有前缀，要写终点的方式，如 to bottom
  - 没有私有前缀正确写法:`background-image: linear-gradient(to bottom,red,yellow);`
  - 没有私有前缀错误写法:`background-image: linear-gradient(bottom,red,yellow);`
- 写私有前缀要写起点的方式 如top
  - 有私有前缀正确的写法:`background-image: -webkit-linear-gradient(top,red,yellow);`
  - 有私有前缀错误的写法:`background-image: -webkit-linear-gradient(to top,red,yellow);`