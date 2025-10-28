## 代理和反射

## Window

### 窗口关系

如果当前窗口是最上层窗口,是parent、top、self都是window对象

```js
console.log(window.parent);
console.log(window.top);
console.log(window.self);
//Window {window: Window, self: Window, document: document, name: '', location: Location, …}
```

### 窗口位置与像素比

窗口相对于屏幕左侧的位置:screeLeft

窗口相对于屏幕顶部的位置:screeTop

可以使用moveTo()和moveBY()移动窗口

moveTo接收两个参数,新位置的绝对坐标x和坐标y

moveBY接收相对于当前位置在两个方向上移动的像素数 

### 窗口大小

4个属性:innerWidth、innerHeight、outerWidth、outerHeight

outerWidth、outerHeight返回浏览器窗口自身的大小（不管是在最外层window上使用,还是在窗格<frame>中使用）

innerWidth、innerHeight返回浏览器窗口中页面视口的大小(不包括浏览器边框和工具栏)

clientWidth、clientHeight返回页面视口的宽度和高度

```js
<script>
  let pageWidth = window.innerWidth;
	let pageHeight = window.innerHeight;
	if (typeof pageHeight != "number") {
  if (document.compatMode == "CSS1Compat") {
    pageWidth = document.documentElement.clientWidth;
    pageHeight = document.documentElement.clientHeight;
    } else {
      pageWidth = document.body.clientWidth;
      pageHeight = document.body.clientHeight;
     }
	}
  console.log("pageWidth", pageWidth);
  console.log("pageHeight", pageHeight);
</script>
```

resizeTo()和resizeBy()方法调整窗口大小,接收两个参数宽度和高度

### 视口位置

window.pageXoffset/window.scrollX

window.pageYoffset/window.scrollY

使用scroll()、scrollTo()、scrollBy()方法滚动页面

```js
window.scrollBy(0,100)//当前视口向下滚动100像素
window.scrollBy(40,100)//当前视口向右滚动100像素
window.scrollTo(0,0)//滚动到页面左上角
window.scrollTo(40,40)//滚动到距离屏幕左边和顶边40像素的位置
window.scrollTo({
  left:100,
  top:100,
  behavior:"auto"//正常滚动
})
window.scrollTo({
  left:100,
  top:300,
  behavior:"smooth"//平滑滚动
})
```

### 打开新窗口

window.open()检测弹窗是否被禁用

接收四个参数:加载的URL、目标窗口、特性字符串、表示新窗口在浏览器历史记录中是否替代当前加载页面的布尔值

一般传三个参数，最后一参数只有在不打开新窗口时使用

```javascript
<script>
  let blocked = false;
  try {
    let wroxWin = window.open("http://www.baidu.com", "_blank");
    if (wroxWin == null) {
      blocked = true;
    }
  } catch (error) {
    blocked = false;
  }
  if (blocked) {
    alert("弹窗被屏蔽了");
  }
</script>
```

### 系统对话框

三个：alert()、confirm()、promt()

另外两个对话框:window.find()、window.print(),以上两种方法是异步的

```javascript
    <script>
      if (confirm("请点击")) {
        let input = prompt("确定了输入内容:");
        if (input) {
          alert(`欢迎你${input}`);
        }
      } else {
        alert("取消了");
      }
      let select = prompt("1查找2打印:");
      if (select == 1) {
        window.find();
      } else {
        window.print();
      }
    </script>
```

## location

