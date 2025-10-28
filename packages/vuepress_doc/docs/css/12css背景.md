# 背景

## 背景颜色

`background-color: 颜色色值; `

## 背景图片

### 背景图

- `background-image: url(路径);`
- 路径可以是绝对路径或者相对路径,注意外部CSS的路径
- 背景图必须要求元素具有宽度和高度

### 背景图和img的区别

- 尺寸角度
  - img具有自己的尺寸，不设置宽度高度，可以直接显示 （如同照片）
  - 背景图必须设置宽度和高度 （如同打印）
- 增加内容角度
  - img图片上不可以直接写文字，除非在img盒子外部定位
  - 背景图是可以在图片上写文字的，图其实和颜色一样
- 功能角度
  - img一般用于产品展示，可以根据素材更新
  - 背景图一般左大背景或者更新小图标icon

### 背景图平铺

- `background-repeat:repeat;` 默认值 横向纵向都
- `background-repeat:no-repeat;` 不平铺
- `background-repeat:repeat-x;` x轴平铺
- `background-repeat:repeat-y;` y轴平铺

### 背景图定位

- `background-position`可以改变背景图的默认的位置，默认位置在元素的左上角。

- 调整背景图在元素中的位置，有2个方向：x轴方向和y轴方向。

  - `background-position:x轴 y轴` 两个方向
  - `background-position-x` 单独定义x轴
  - `background-position-y` 单独定义y轴

- `background-position`

  取值

  - 可以使用长度单位，如：`px`、`pt`、`em`、`%`等
  - 关键字：`top`、`bottom`、`center`、`right`、`left`
  - 取值可以为正值和负值，正值向右移动负值向左移动

### 背景图尺寸

- `background-size`属性来控制背景图片的大小
- 在拉伸方向中有宽度拉伸和高度拉伸两种，所以可以指定两个值`background-size:x 轴拉伸 y轴拉伸;`
- 取值
  - 取1个值，这个值指定图片的宽度，图片的高度隐式的为`auto`
  - 尺寸可以为`px`、`pt`、`em`、`%`
  - 关键词
    - `cover:`铺满整个容器的宽高，而图片多出的部分则会被裁掉；
    - `contain:`容器内至少有一张完整的图，`no-repeat`情况下容器会有留白区域。`repeat`情况下留白区域则平铺背景图

### 背景的简写方式

- `background:color image repeat position;`简写属性，四组值用空格分开,没有顺序
- `background`简写中不包括`background-size`，`size`需要单独写
- `background`最简写法可以是`background：color `或者 `background：url`，其他不可以
- 简写的弊端：简写的方式会覆盖上边定义好的