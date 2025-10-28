---
title: DOM操作
date: 2021-05-07
categories: 
- Web前端
author: Pythl
tags:
- JavaScript
- Web前端
---
## DOM 四步:

1. 查找触发事件的元素
2. 为找到的元素绑定事件处理函数
3. 查找要修改的元素
4. 修改元素

### 1.不需要查找就可直接获取的元素对象:5 个

- document—-根节点
- document.documentElement—-html
- document.head—-head
- document.body—-body
- document.forms[i]—-form

### 2.按节点间关系查找:

如果已经获得一个元素对象，找周围附近的元素对象时，就用按节点间关系查找：2 大类关系，6 个属性

### a.父子关系:4 个属性

- 元素.parentElement 一个元素的父元素
  - 元素.parentNode
- 元素.children 一个元素的所有的子元素
- 元素.firstElementChild 第一个子元素
- 元素.lastElementChild 最后一个子元素

### b.兄弟关系:2 个属性

1. 元素的前一个兄弟:
   - 元素.previousElementSibling
2. 元素的后一个兄弟:
   - 元素.nextElementSibling

### 3.按 HTML 特征查找元素:4 个函数

- 如果用一个特征就能找到想要的元素，就用按 HTML 特征查找：4 个方法:
  1. 按 id 查找:
     - var.一个元素对象=document.getElementByld（"id 名"）
  2. 按标签名查找:
     - var.类数组对象=任意父元素.getElementsByTagName（"标签名"）
  3. 按 class 名查找:
     - var·类数组对象=任意父元素.getElementsByClassName（"class 名"）
  4. 按 name 名查找表单元素:
     - var-类数组对象=document.getElementsByName（"name 名"）

### 4.按选择器查找元素:如果查找条件复杂时,用 2 个函数查找

- 如果通过复杂的查找条件，才能找到想要的元素时，就用按选择器查找:
- 2 个方法:
  1. 只查找一个符合要求的元素:
     - var.一个元素对象=任意父元素.queryselector（"选择器"）
  2. 查找多个符合要求的元素:
     - var·类数组对象=任意父元素.querySelectorAlI（"选择器"）

`总结:查找方法的返回值:`

1. 如果原函数返回下标位置 i，则如果找不到，返回-1.
2. 如果原函数返回一个对象或数组，则如果找不到，返回 null.
3. 如果原函数返回一个类数组对象，则如果找不到，返回空类数组对象{……1ength：0}

# 修改元素三种方式

## 1.修改内容: 3 种内容可修改:

1. 获取或修改元素的 HTML 内容:
   - 元素.innerHTML
2. 获取或修改元素的纯文本内容:
   - 元素.textContent
3. 获取或修改表单元素的值:
   - 表单元素.value

`总结`:

- 绝大多数情况卜，用.innerHTML 就够了！
- 除非在获取内容时，确实希望去掉内嵌标签，只要文本时，才用 textContent.
- 获取或修改表单元素的值表单元素.value

## 2.属修改性 3 种:

### a.字符串类型的 HTML 标准属性·2 种.

1. 旧核心 DOM-4 个函数

   1. 元素.getAttribute（"属性名")
   2. 元素.setAtribute（"属性名"，"属性值"）
   3. var bool=元素.hasAttribute("属性名")
   4. 元素.removeAttribute（"属性名"）

   `优点:`

   优点: 万能, 缺点: 繁琐

2. 新 HTML·DOM·

   - 元素.属性名 获取
   - 元素.属性名="属性值" 赋值
   - 元素.属性名!=="" 判断是否有属性值
   - 元素.属性名="" 属性没有设置值,无效的属性

   `优点:`

   - 简单, 缺点: 不万能

3. 特例: class 属性:

   1. 核心 DOM: 可以

      元素对象.getAttribute("class")

      元素对象.setAttribute("class","新 class")

   2. HTML DOM

      必须 元素对象.className

### b.bool 类型的 HTML 标准属性：

- 注意

  `bool类型的HTML标准属性只能用·"元素.属性名”操作`

  `不能用核心DOM4个函数`

### c.自定义扩展属性：HTML5 标准

何时使用:

- 代替 id、class、元素等选择器作为查找触发事件的元素的条件
- 在客户端元素上临时缓存业务数据

1. HTML 中:
   - 元素·data-自定义属性名="属性值"
2. JS 中:

   1. 核心 DOM:

      - 获取

        var 属性值=元素.getAttribute("data-自定义属性名")

      - 设置

        元素.setAttribute("data-自定义属性名","属性值")

   2. HTML5 标准:

      - 获取

        元素.dataset.自定义属性名

      - 设置

        `元素.dataset.自定义属性名=属件值`

3. 查找带有自定义扩展属性的元素

   属性选择器[data-自定义属性=属性值]

## 3.修改样式

1. 修改元素的内联样式:

   - 只修改一个 CSS 属性时：

     元素.style.css 属性="属性值"

   - 批量修改多个 css 属性时都用 class：

     元素.className="class 名"

2. 获取元素的完整样式：

   var style=getComputedstyle（元素对象）

   style.css 属性名 计算后的样式都是只读的

# 添加/修改元素

## 1.只添加一个元素:三步

1. 创建一个空元素
   - var 新元素=document.createElement（"标签名"）
2. 为元素设置关键属性
   - 新元素.属性名=属性值
3. 将新元素添加到指定的父元素下：3 种.

   1. 末尾追加

      父元素.appendChild（新元素）

   2. 插入到一个元素前

      父元素.insertBefore（新元素，，现有元素）

   3. 替换现有元素

      父元素.replaceChild（新元素，，现有元素）

## 2.优化

如果添加多个元素，尽量减少操作 DOM 树的次数

1. 如果同时添加父元素和子元素，应该先将子元素添加到父元素，最后再一次性将父元素添加到 DOM 树。
2. 如果父元素已经在页面上，需要同时添加多个平级子元素，应该用文档片段：3 步

   1. 先创建文档片段对象:

      var-frag=document.createDocumentFragment( );

   2. 将子元素添加到文档片段对象中:

      frag.appendChild（子元素）

   3. 最后将文档片段对象一次性添加到 DOM 树上父元素下

      父元素.appendChild（frag）

### 3.删除元素

父元素.removeChild（要删除的元素）

### 4.事件:

1. 事件绑定:3 种
   1. <元素 on 事件名="事件处理函数（）">\
      - function-事件处理函数（）{...}
   2. .一个元素的一个事件属性上，只绑定一个事件处理函数，不会动态增加或减少：
      - 元素.on 事件名=function（）{.…}
   3. 一个元素的一个事件上，需要同时绑定多个事件处理函数，还可能动态添加或移除。
      - 元素.addEventListener（"事件名”，事件处理函数）
      - 元素.removeEventlistener（"事件名"原事件处理函数）
2. 事件模型：
   - 3 个阶段：
     1. 捕获
     2. 目标触发
     3. 冒泡
3. 获得事件对象定义事件绑定时元素
   - on 事件名=function（e）{·/触发事件时 e=event}
4. 取消冒泡/停止蔓延：
   - e.stopPropagation（）。
5. 当多个子元素都要绑定相同事件时，利用冒泡/事件委托 3 步:
   1. 事件绑定在父元素上一份
   2. 用 e.target 代替 this 获得实际点击的那个子元素
   3. 先验证 e.target 的特征是想要的元素，才继续执行后续操作
      - e.target.nodeName === "BUTTON"
6. 阻止元素自带的默认行为：e.preventDefault（）
7. 获得鼠标位置:
   - 鼠标位置相对屏幕左上角的距离.e.screenx……e.screenY
   - 鼠标位置相对浏览器文档显示区左上角的距离·e.clientx……e.clientY
   - 鼠标位置相对事件所在元素左上角的距离 e.offsetX……e.offsetY
8. 窗口滚动事件
   1. 当滚动条滚动时自动触发：
      - window.onscroll=function（）{}
   2. 获取滚动条滚动过的距离:
      - var-scrollTop=document.body.scrollToplIdocument.documentElement.scrollTop；
   3. 控制滚动条滚动到指定位置:
      - window.scrollTo（0,要滚动到的位置）
