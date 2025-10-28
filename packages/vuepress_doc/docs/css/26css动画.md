# 动画

## 关键帧

`@keyframes` 是CSS中的@规则，通过在动画序列中定义关键帧的样式，来控制CSS动画序列中的步骤。

```css
@keyframes move{/*样式列表*/ 0%{  transform:translate(0); } 100%{  transform:translate(600px); }}
```

## 动画名称

- `animation-name`属性就是指定动画要使用哪一个关键帧。
- 只有动画名称还是无法运动，需要时间的配合

```css
div{width:100px;height:100px;background-color:red;/*这个元素使用关键帧*/animation-name:move;}@keyframes move{0%{transform:translate(0);}100%{transform:translate(600px);}}
```

## 动画持续时间

`animation-duration`属性代表一个动画周期的时长，单位为秒(s)或者毫秒(ms)，默认值0秒。

例子

```css
div{/*这个元素使用关键帧*/animation-name:move;/* 动画时长 */animation-duration: 1s;}@keyframes move{0%{transform:translate(0);}100%{transform:translate(600px);}}
```

## 动画的运动方式

`animation-timing-function`动画的运动方式

- ease;默认
- ease-in;
- ease-out;
- ease-in-out;
- linear;
- steps(数值, 定位) 定位：start/end 默认end指逐步运动

```css
div{width:30px;height:30px;margin:20px auto;animation-name:zhuan;animation-duration:1s;}@keyframes zhuan{0%{}100%{transform:rotate(360deg);}}.a1{animation-timing-function:linear;}/*平滑的旋转*/.b1{animation-timing-function:linear;}/*平滑的旋转*/.a2{animation-timing-function:steps(4);}/*断续旋转分4段*/.b2{animation-timing-function:steps(8);}/*断续旋转分8段*/
```

## 动画的延迟时间

`animation-delay`动画的延迟时间 例子：

```
div{/*这个元素使用关键帧*/animation-name:move;/* 动画时长 */animation-duration: 1s;/* 运动方式 */animation-timing-function: linear;/* 动画延迟时间 */animation-delay: 2s;}
```

## 动画的运行次数

- `animation-iteration-count` 规定动画被播放的次数，默认1。
- 指定一个数字，没有单位，定义播放多少次动画
- `infinite`指定动画应该播放无限次（永远）

## 结束状态

在动画运行到某个位置的时候，动画停止，元素会迅速回到起始位置

- `animation-fill-mode`:设置动画结束时盒子的状态
- 属性值：`forwards`保持动画结束后的状态
- 属性值：`backwards`动画结束后回到最初的状态

例子：足球停留在门前

```css
.ball{width:50px;position:absolute;top:50%;left:50%;animation-name:move;animation-duration:2s;/*没设置结束状态，会回到最初的状态*/animation-fill-mode:backwards;/*默认*/animation-fill-mode:forwards;/*保持结束时状态*/}
```

## 动画化执行顺序

`animation-direction`属性是动画的执行顺序 - 属性值：`normal` 正向，默认值 - 属性值：`reverse` 反向 - 例子：猴塞雷增加反向

```css
.hsl {  width: 100px;  height: 100px;  background-color: red;  animation-name: move;  animation-duration: 2s;  /* 动画执行顺序 -反向*/  animation-direction: reverse;}
```

## 简写方式

```css
animation: 2s 3s move linear 1 forwards reverse;
```

- animation: 动画执行时间 延迟时间 执行关键帧名称 运动方式 运动次数 结束状态;
- 最简方式 animation: 动画执行时间 执行关键帧名称;

## 动画停止

- `animation-play-state`属性规定动画是否正在运行或暂停。
- 属性值：`running` 运动的，默认值
- 属性值：`paused` 暂停的

```css
.box:hover .hsl {  animation-play-state: running;  animation-play-state: paused;  background-color: blue;}
```

```css
ul{display:flex;margin:0;padding:0;list-style:none;/*调用动画*/animation:6s move infinite linear;/*宽度是父级的两倍*/width:200%;}
```
