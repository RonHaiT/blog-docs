# css选择器

- `CSS1`（1996年推出）：`CSS1`是第一版的CSS规范，它引入了一套基本的样式属性和选择器，使得开发者可以通过样式表将样式应用于HTML文档。`CSS1`提供了对字体、颜色、背景、边框等基本样式的控制。它为网页布局和样式提供了一些基础，但功能相对有限。

- 

  `CSS2`（1998年推出）：`CSS2`是CSS的第二版规范，引入了更多的功能和选择器，增强了样式控制的能力。它引入了浮动、定位和层叠等特性，使得开发者能够更好地控制和布局网页元素。`CSS2`还引入了伪类和伪元素选择器，允许开发者根据元素的状态或位置选择应用样式。

- 

  `CSS3`（2001年开始，持续发展）：`CSS3`是`CSS`的下一代规范，由一系列模块组成，每个模块引入了新的特性和功能。`CSS3`引入了更多的选择器、盒模型属性、颜色和背景属性、文本效果、过渡和动画效果、多列布局等。它还引入了媒体查询（Media Queries），允许开发者根据设备的属性和特征应用不同的样式，从而实现响应式设计。`CSS3`的发展是渐进式的，新的模块和特性不断被添加和标准化。

需要注意的是，`CSS3`并不是一个完整的标准版本，而是一个包含多个模块的集合。各个模块的发展和支持程度可能有所不同。不过，通常人们将从`CSS3`引入的新功能和特性统称为`CSS3`，以区别于较早的`CSS`版本。开发者可以根据目标浏览器和需求选择使用`CSS3`的特性，并通过特性检测和前缀来确保在不同浏览器中的兼容性。

## 选择器是什么

`CSS` 选择器是` CSS` 规则的第一部分。它是元素和其他部分组合起来告诉浏览器哪个 HTML 元素应当是被选为应用规则中的 `CSS` 属性值的方式。选择器所选择的元素，叫做“选择器的对象”。

以下是一些常见的` CSS` 选择器：

- **元素选择器（Element Selector）：**通过元素名称选择 HTML 元素。例如，`p` 选择器将选择所有 `<p>` 元素。

- **类选择器（Class Selector）：**通过类别名称选择具有特定类别的 HTML 元素。类选择器以 `.` 开头，后面跟着类别名称。例如，`.highlight` 选择器将选择所有具有类别为 "highlight" 的元素。

- **ID 选择器（ID Selector）：**通过元素的唯一标识符（ID）选择 HTML 元素。ID 选择器以 `#` 开头，后面跟着 ID 名称。例如，`#logo` 选择器将选择具有 ID 为 "logo" 的元素。

- **属性选择器（Attribute Selector）：**通过元素的属性选择 HTML 元素。属性选择器可以根据属性名和属性值进行选择。例如，`input[type="text"]` 选择器将选择所有 `type` 属性为 "text" 的 `<input>` 元素。

  或者根据一个有特定值的标签属性是否存在来选择：`a[href="https://example.com"]`

- **后代选择器（Descendant Selector）：**通过指定元素的后代关系选择 HTML 元素。后代选择器使用空格分隔元素名称。例如，`div p` 选择器将选择所有在 `<div>` 元素内的 `<p>` 元素。

- **子元素选择器（Child Selector）：**通过指定元素的直接子元素关系选择 HTML 元素。子元素选择器使用 `>` 符号分隔父元素和子元素。例如，`ul > li` 选择器将选择所有 `<ul>` 元素的直接子元素中的 `<li>` 元素。

- **相邻兄弟选择器（Adjacent Sibling Selector）：**通过指定元素之间的相邻兄弟关系选择 HTML 元素。相邻兄弟选择器使用 `+` 符号分隔两个相邻元素。例如，`h2 + p` 选择器将选择紧接在 `<h2>` 元素后的 `<p>` 元素。

- **通用选择器（Universal Selector）：**选择所有 HTML 元素。通用选择器使用 `*` 符号。例如，`*` 选择器将选择页面上的所有元素。

- 伪类与伪元素选择器：`a:hover``:hover`伪类会在鼠标指针悬浮到一个元素上的时候选择这个元素，`::first-line` 是一个伪元素选择器，用于选择块级元素的第一行文本。它可以让你对第一行文本应用特定的样式，例如字体、颜色、大小等

- **运算符选择器**

  1. **相邻兄弟选择器** (`+`)：选择紧接在某个元素之后的第一个兄弟元素
  2. **通用兄弟选择器** (`~`)：选择某个元素之后的所有兄弟元素。
  3. **后代选择器** (` `)：选择某个元素内部的所有后代元素。
  4. **子元素选择器** (`>`)：选择某个元素的直接子元素。
  5. **伪类选择器**（如 `:nth-child()`、`:first-child`、`:last-child` 等）：用于选择特定状态或位置的元素。

## 类型选择器

**类型选择器**有时也叫做*标签名选择器*或者是**元素选择器**，因为它在文档中选择了一个 HTML 标签/元素的缘故。类型选择器对大小写不敏感。

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <style>
      span {
        background-color: yellow;
      }

      strong {
        color: rebeccapurple;
      }

      em {
        color: rebeccapurple;
      }
    </style>
  </head>
  <body>
    <h1>大家好，我是隆海</h1>
    <p>乐以忘优，平安是福</p>

    <p>官网：www.ronhai.com</p>

    <p>文档中心：doc.ronhai.com</p>
  </body>
</html>
```

## 全局选择器

全局选择器，是由一个星号（`*`）代指的，它选中了文档中的所有内容（或者是父元素中的所有内容，比如，它紧随在其他元素以及邻代运算符之后的时候）。

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <style>
      * {
        margin: 0;
      }
    </style>
  </head>
  <body>
    <h1>大家好，我是隆海</h1>
    <p>乐以忘优，平安是福</p>

    <p>官网：www.ronhai.com</p>

    <p>文档中心：doc.ronhai.com</p>
  </body>
</html>
```

这种行为有时能在“重置样式表”中看到，其中所有浏览器所做的样式化都会被忽略。这些一度很受欢迎，但是把所有的样式化忽略掉的话，通常就是指，你必须做把这些样式带回来的工作！因此我们应小心使用全局选择器，以处理诸如下面所述之类的很特殊的情况。

### 通配符选择器（`*`）

### 优点

1. **简便性**：可以一次性选择所有元素，简化代码书写。
2. **重置样式**：常用于全局重置样式，比如将所有元素的边距和填充设置为 0。
3. **调试**：在调试时，可以快速查看所有元素的样式影响。

### 缺点

1. **性能问题**：选择所有元素可能会导致性能下降，尤其是在大型文档中。
2. **样式冲突**：可能会影响不需要修改的元素，导致样式冲突或不一致。
3. **可读性差**：过度使用全局选择器会降低代码的可读性和维护性，难以追踪样式来源。

总体来说，使用全局选择器时应谨慎，通常建议结合其他选择器来提高效率和可维护性。

### 常用于

1. 重置样式，如margin,padding等

2. 全局选择器的一种用法是让选择器更易读，更明显地表明它们的作用。

   如果我想选中任何`<article>`元素的第一子元素，不论它是什么元素，都给它加粗，我可以将[`:first-child`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:first-child)选择器，用作`<article>`元素选择器的一个后代选择器：

   ```css
   article :first-child {
   }
   ```

   但是这会和`article:first-child`混淆，而后者选择了作为其他元素的第一子元素的`<article>`元素。

   为了避免这种混淆，我们可以向`:first-child`选择器加入全局选择器，这样选择器所做的事情很容易就能看懂。选择器正选中`<article>`元素的*任何*第一子元素：

   ```css
   article *:first-child {
   }
   ```

## 类选择器

类选择器以一个句点（`.`）开头，会选择文档中应用了这个类的所有物件。

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <style>
      .highlight {
        background-color: yellow;
      }
    </style>
  </head>
  <body>
    <h1>大家好，我是隆海</h1>
    <p>乐以忘优，平安是福</p>

    <p class="highlight">官网：www.ronhai.com</p>

    <p>文档中心：doc.ronhai.com</p>
  </body>
</html>
```

### 指向特定元素的类

你能建立一个指向应用一个类的特定元素。

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <style>
      span.highlight {
        background-color: yellow;
      }

      p.highlight {
        background-color: pink;
      }
    </style>
  </head>
  <body>
    <h1>大家好，我是隆海</h1>
    <p>乐以忘优，平安是福</p>

    <p class="highlight">官网：www.ronhai.com</p>

    <span>文档中心：doc.ronhai.com</span>
  </body>
</html>
```

### 多个类被应用的时候指向一个元素

你能对一个元素应用多个类，然后分别指向它们，或者仅仅在选择器中存在所有这些类的时候选择这一元素。在你的站点上，构建可以以不同方式组合起来的组件的时候，这会有用。

为了告诉浏览器我们只想匹配带有所有这些类的元素，我们可以将这些类不加空格地连成一串。

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <style>
      .notebox {
        border: 4px solid #666;
        padding: 0.5em;
      }

      .notebox.warning {
        border-color: orange;
        font-weight: bold;
      }

      .notebox.danger {
        border-color: red;
        font-weight: bold;
      }
    </style>
  </head>
  <body>
    <div class="notebox">我是隆海</div>

    <div class="notebox warning">
      <a href="https:ronhai.com">千万别点</a>
    </div>

    <div class="notebox danger">
      <a href="https://www.baidu.com">危险，点了就跑了</a>
    </div>

    <div class="danger">乐以忘优，平安是福</div>
  </body>
</html>
```

## ID选择器

ID 选择器开头为`#`而非句点，不过基本上和类选择器是同种用法。可是在一篇文档中，一个 ID 只会用到一次。它能选中设定了`id`的元素，你可以在 ID 前面加上类型选择器，只指向元素和 ID 都匹配的类。

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <style>
      #one {
        background-color: yellow;
      }

      h1#heading {
        color: rebeccapurple;
      }
    </style>
  </head>
  <body>
    <div class="one">我是隆海</div>

    <h1 class="danger">
      <div id="heading">乐以忘优，平安是福</div>
      <h2>官网：ronhai.com</h2>
    </h1>
  </body>
</html>
```

## 属性选择器

### 存否和值选择器

这些选择器允许基于一个元素自身是否存在（例如`href`）或者基于各式不同的按属性值的匹配，来选取元素。

| 选择器              | 示例                            | 描述                                                         |
| :------------------ | :------------------------------ | ------------------------------------------------------------ |
| `[*attr*]`          | `a[title]`                      | 匹配带有一个名为*attr*的属性的元素——方括号里的值。           |
| `[*attr*=*value*]`  | `a[href="https://example.com"]` | 匹配带有一个名为*attr*的属性的元素，其值正为*value*——引号中的字符串。 |
| `[*attr*~=*value*]` | `p[class~="special"]`           | 匹配带有一个名为*attr*的属性的元素，其值正为*value*，或者匹配带有一个*attr*属性的元素，其值有一个或者更多，至少有一个和*value*匹配。注意，在一列中的好几个值，是用空格隔开的。 |
| `[*attr*|=*value*]` | `div[lang|="zh"]`               | 匹配带有一个名为*attr*的属性的元素，其值可正为*value*，或者开始为*value*，后面紧随着一个连字符。 |

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <style>
      li[class] {
        font-size: 200%;
      }

      li[class="a"] {
        background-color: yellow;
      }

      li[class~="a"] {
        color: red;
      }
    </style>
  </head>
  <body>
    <h1>Attribute presence and value selectors</h1>
    <ul>
      <li>Item 1</li>
      <li class="a">Item 2</li>
      <li class="a b">Item 3</li>
      <li class="ab">Item 4</li>
    </ul>
  </body>
</html>
```

### 子字符串匹配选择器

这些选择器让更高级的属性的值的子字符串的匹配变得可行。例如，如果你有`box-warning`和`box-error`类，想把开头为“box-”字符串的每个物件都匹配上的话，你可以用`[class^="box-"]`来把它们两个都选中。

| 选择器          | 示例                | 描述                                                         |
| --------------- | ------------------- | ------------------------------------------------------------ |
| `[attr^=value]` | `li[class^="box-"]` | 匹配带有一个名为*attr*的属性的元素，其值开头为*value*子字符串。 |
| `[attr$=value]` | `li[class$="-box"]` | 匹配带有一个名为*attr*的属性的元素，其值结尾为*value*子字符串 |
| `[attr*=value]` | `li[class*="box"]`  | 匹配带有一个名为*attr*的属性的元素，其值的字符串中的任何地方，至少出现了一次*value*子字符串。 |

下个示例展示了这些选择器的用法：

- `li[class^="a"]`匹配了任何值开头为`a`的属性，于是匹配了前两项。
- `li[class$="a"]`匹配了任何值结尾为`a`的属性，于是匹配了第一和第三项。
- `li[class*="a"]`匹配了任何值的字符串中出现了`a`的属性，于是匹配了所有项。

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <style>
      li[class^="a"] {
        font-size: 200%;
      }

      li[class$="a"] {
        background-color: yellow;
      }

      li[class*="a"] {
        color: red;
      }
    </style>
  </head>
  <body>
    <h1>Attribute substring matching selectors</h1>
    <ul>
      <li>ronhai</li>
      <li class="a">Item 1</li>
      <li class="ab">Item 2</li>
      <li class="bca">Item 3</li>
      <li class="bcabc">Item 4</li>
    </ul>
  </body>
</html>
```

### 大小写敏感

如果你想在大小写不敏感的情况下，匹配属性值的话，你可以在闭合括号之前，使用`i`值。这个标记告诉浏览器，要以大小写不敏感的方式匹配 ASCII 字符。没有了这个标记的话，值会按照文档语言对大小写的处理方式，进行匹配——HTML 中是大小写敏感的。

下面的示例中，第一个选择器将会匹配一个开头为`a`的值，这样它只匹配了第一项，因为另外两项开头是大写的 A。第二个选择器使用了大小写不敏感的标记，于是匹配了所有项。

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <style>
      li[class^="a"] {
        background-color: yellow;
      }

      li[class^="a" i] {
        color: red;
      }
    </style>
  </head>
  <body>
    <h1>Case-insensitivity</h1>
    <ul>
      <li class="a">Item 1</li>
      <li class="A">Item 2</li>
      <li class="Ab">Item 3</li>
    </ul>
  </body>
</html>
```

## 伪类和伪元素

伪类是选择器的一种，它用于选择处于特定状态的元素，比如当它们是这一类型的第一个元素时，或者是当鼠标指针悬浮在元素上面的时候。它们表现得会像是你向你的文档的某个部分应用了一个类一样，帮你在你的标记文本中减少多余的类，让你的代码更灵活、更易于维护。

### 伪类

伪类就是开头为冒号的关键字

```css
:pseudo-class-name
```

### 伪元素

伪元素以类似方式表现，不过表现得是像你往标记文本中加入全新的 HTML 元素一样，而不是向现有的元素上应用类。伪元素开头为双冒号`::`。

```css
::pseudo-element-name
```

### 把伪类和伪元素组合起来

如果你想让第一段的第一行加粗，你需要把`:first-child`和`::first-line`选择器放到一起。试着编辑前面的实时示例，让它使用下面的 CSS。这里的意思是，我们想选择一个`<article>`元素里面的第一个`<p>`元素的第一行。

```css
article p:first-child::first-line {
  font-size: 120%;
  font-weight: bold;
}
```

### 生成带有::before 和::after 的内容

有一组特别的伪元素，它们和[`content`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/content)属性一同使用，使用 CSS 将内容插入到你的文档中中。

**用途：**

- 这些伪元素的更推荐的用法是插入一个图标

- 伪元素经常用于插入空字符串，其后可以像页面上的其他元素被样式化。

  `::before`和`::after`伪元素与`content`属性的共同使用，在 CSS 中被叫做“生成内容”，而且你会见到这种技术被用于完成各种任务

### 在线生成箭头

它帮你用 CSS 生成一个箭头：https://cssarrowplease.com/

### 常用伪类

| 选择器                                                       | 描述                                                         |
| ------------------------------------------------------------ | ------------------------------------------------------------ |
| [`:active`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:active) | 在用户激活（例如点击）元素的时候匹配。                       |
| [`:any-link`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:any-link) | 匹配一个链接的`:link`和`:visited`状态。                      |
| [`:blank`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:blank) | 匹配空输入值的[``元素](https://developer.mozilla.org/zh-CN/docs/Web/HTML/Element/input)。 |
| [`:checked`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:checked) | 匹配处于选中状态的单选或者复选框。                           |
| [`:current`](https://developer.mozilla.org/en-US/docs/Web/CSS/:current) | 匹配正在展示的元素，或者其上级元素。                         |
| [`:default`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:default) | 匹配一组相似的元素中默认的一个或者更多的 UI 元素。           |
| [`:dir`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:dir) | 基于其方向性（HTML[`dir`](https://developer.mozilla.org/zh-CN/docs/Web/HTML/Global_attributes/dir)属性或者 CSS[`direction`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/direction)属性的值）匹配一个元素。 |
| [`:disabled`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:disabled) | 匹配处于关闭状态的用户界面元素                               |
| [`:empty`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:empty) | 匹配除了可能存在的空格外，没有子元素的元素。                 |
| [`:enabled`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:enabled) | 匹配处于开启状态的用户界面元素。                             |
| [`:first`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:first) | 匹配[分页媒体](https://developer.mozilla.org/zh-CN/docs/Web/CSS/CSS_paged_media)的第一页。 |
| [`:first-child`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:first-child) | 匹配兄弟元素中的第一个元素。                                 |
| [`:first-of-type`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:first-of-type) | 匹配兄弟元素中第一个某种类型的元素。                         |
| [`:focus`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:focus) | 当一个元素有焦点的时候匹配。                                 |
| [`:focus-visible`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:focus-visible) | 当元素有焦点，且焦点对用户可见的时候匹配。                   |
| [`:focus-within`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:focus-within) | 匹配有焦点的元素，以及子代元素有焦点的元素。                 |
| [`:future`](https://developer.mozilla.org/en-US/docs/Web/CSS/:future) | 匹配当前元素之后的元素。                                     |
| [`:hover`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:hover) | 当用户悬浮到一个元素之上的时候匹配。                         |
| [`:indeterminate`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:indeterminate) | 匹配未定态值的 UI 元素，通常为[复选框](https://developer.mozilla.org/zh-CN/docs/Web/HTML/Element/input/checkbox)。 |
| [`:in-range`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:in-range) | 用一个区间匹配元素，当值处于区间之内时匹配。                 |
| [`:invalid`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:invalid) | 匹配诸如`<input>`的位于不可用状态的元素。                    |
| [`:lang`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:lang) | 基于语言（HTML[lang](https://developer.mozilla.org/zh-CN/docs/Web/HTML/Global_attributes/lang)属性的值）匹配元素。 |
| [`:last-child`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:last-child) | 匹配兄弟元素中最末的那个元素。                               |
| [`:last-of-type`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:last-of-type) | 匹配兄弟元素中最后一个某种类型的元素。                       |
| [`:left`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:left) | 在[分页媒体](https://developer.mozilla.org/zh-CN/docs/Web/CSS/CSS_paged_media)中，匹配左手边的页。 |
| [`:link`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:link) | 匹配未曾访问的链接。                                         |
| [`:local-link`](https://developer.mozilla.org/en-US/docs/Web/CSS/:local-link) | 匹配指向和当前文档同一网站页面的链接。                       |
| [`:is()`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:is) | 匹配传入的选择器列表中的任何选择器。                         |
| [`:not`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:not) | 匹配作为值传入自身的选择器未匹配的物件。                     |
| [`:nth-child`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:nth-child) | 匹配一列兄弟元素中的元素——兄弟元素按照*an+b*形式的式子进行匹配（比如 2n+1 匹配元素 1、3、5、7 等。即所有的奇数个）。 |
| [`:nth-of-type`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:nth-of-type) | 匹配某种类型的一列兄弟元素（比如，`<p>`元素）——兄弟元素按照*an+b*形式的式子进行匹配（比如 2n+1 匹配元素 1、3、5、7 等。即所有的奇数个）。 |
| [`:nth-last-child`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:nth-last-child) | 匹配一列兄弟元素，从后往前倒数。兄弟元素按照*an+b*形式的式子进行匹配（比如 2n+1 匹配按照顺序来的最后一个元素，然后往前两个，再往前两个，诸如此类。从后往前数的所有奇数个）。 |
| [`:nth-last-of-type`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:nth-last-of-type) | 匹配某种类型的一列兄弟元素（比如，`<p>`元素），从后往前倒数。兄弟元素按照*an+b*形式的式子进行匹配（比如 2n+1 匹配按照顺序来的最后一个元素，然后往前两个，再往前两个，诸如此类。从后往前数的所有奇数个）。 |
| [`:only-child`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:only-child) | 匹配没有兄弟元素的元素。                                     |
| [`:only-of-type`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:only-of-type) | 匹配兄弟元素中某类型仅有的元素。                             |
| [`:optional`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:optional) | 匹配不是必填的 form 元素。                                   |
| [`:out-of-range`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:out-of-range) | 按区间匹配元素，当值不在区间内的时候匹配。                   |
| [`:past`](https://developer.mozilla.org/en-US/docs/Web/CSS/:past) | 匹配当前元素之前的元素。                                     |
| [`:placeholder-shown`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:placeholder-shown) | 匹配显示占位文字的 input 元素。                              |
| [`:playing`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:playing) | 匹配代表音频、视频或者相似的能“播放”或者“暂停”的资源的，且正在“播放”的元素。 |
| [`:paused`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:paused) | 匹配代表音频、视频或者相似的能“播放”或者“暂停”的资源的，且正在“暂停”的元素。 |
| [`:read-only`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:read-only) | 匹配用户不可更改的元素。                                     |
| [`:read-write`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:read-write) | 匹配用户可更改的元素。                                       |
| [`:required`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:required) | 匹配必填的 form 元素。                                       |
| [`:right`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:right) | 在[分页媒体](https://developer.mozilla.org/zh-CN/docs/Web/CSS/CSS_paged_media)中，匹配右手边的页。 |
| [`:root`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:root) | 匹配文档的根元素。                                           |
| [`:scope`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:scope) | 匹配任何为参考点元素的元素。                                 |
| [`:valid`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:valid) | 匹配诸如`<input>`元素的处于可用状态的元素。                  |
| [`:target`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:target) | 匹配当前 URL 目标的元素（例如如果它有一个匹配当前[URL 分段](https://en.wikipedia.org/wiki/Fragment_identifier)的元素）。 |
| [`:visited`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:visited) | 匹配已访问链接。                                             |

### 常用伪元素

| 选择器                                                       | 描述                                                 |
| ------------------------------------------------------------ | ---------------------------------------------------- |
| [`::after`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/::after) | 匹配出现在原有元素的实际内容之后的一个可样式化元素。 |
| [`::before`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/::before) | 匹配出现在原有元素的实际内容之前的一个可样式化元素。 |
| [`::first-letter`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/::first-letter) | 匹配元素的第一个字母。                               |
| [`::first-line`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/::first-line) | 匹配包含此伪元素的元素的第一行。                     |
| [`::grammar-error`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/::grammar-error) | 匹配文档中包含了浏览器标记的语法错误的那部分。       |
| [`::selection`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/::selection) | 匹配文档中被选择的那部分。                           |
| [`::spelling-error`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/::spelling-error) | 匹配文档中包含了浏览器标记的拼写错误的那部分。       |

## 关系选择器

关系选择器（Combinator），因为它们在其他选择器之间和其他选择器与文档内容的位置之间建立了一种有用的关系的缘故。

### 后代选择器

后代选择器——典型用单个空格（" "）字符——组合两个选择器，比如，第二个选择器匹配的元素被选择，如果他们有一个祖先（父亲，父亲的父亲，父亲的父亲的父亲，等等）元素匹配第一个选择器。选择器利用后代组合符被称作后代选择器。

```css
body article p
```

### 子代关系选择器

子代关系选择器是个大于号（`>`），只会在选择器选中直接子元素的时候匹配。继承关系上更远的后代则不会匹配。

```css
article > p
```

### 相邻兄弟

邻接兄弟选择器（`+`）用来选中恰好处于另一个在继承关系上同级的元素旁边的物件。

```css
p + img
```

### 通用兄弟选择器

如果你想选中一个元素的兄弟元素，即使它们不直接相邻，你还是可以使用通用兄弟关系选择器（`~`）。

```css
p ~ img
```

### 关系选择器

你能用关系选择器，将任何在我们前面的学习过程中学到的选择器组合起来，选出你的文档中的一部分。

```css
ul > li[class="a"] {
}
```

建立一长列选中你的文档中很明确的部分的选择器的时候，小心一些。这些 CSS 规则难以复用，因为你让选择器在表示标记文本中的元素的相对位置上过于明确。

## 选择器列表

如果你有多个使用相同样式的` CSS` 选择器，那么这些单独的选择器可以被混编为一个选择器列表，这样，规则就可以应用到所有的单个选择器上了。

```css
h1{
    color:blue;
}
.rh {
     color:blue;
}
```

可以合并起来

```css
h1,
.rh {
  color: blue;
}
```

## 选择器权重

CSS 代表**层叠样式表**（Cascading Style Sheets），理解第一个词*层叠*（cascade）很重要——层叠的表现方式是理解 CSS 的关键。

### [层叠](https://developer.mozilla.org/zh-CN/docs/Learn/CSS/Building_blocks/Cascade_and_inheritance#层叠)

样式表[**层叠**](https://developer.mozilla.org/zh-CN/docs/Web/CSS/Cascade)——简单的说，就是 CSS 规则的顺序很重要；当应用两条同级别的规则到一个元素的时候，写在后面的就是实际使用的规则。

### 继承

继承也需要在上下文中去理解——一些设置在父元素上的 CSS 属性是可以被子元素继承的，有些则不能。继承的属性如下：

**文本相关属性**：

- `color`
- `font`
- `font-family`
- `font-size`
- `font-style`
- `font-variant`
- `font-weight`
- `letter-spacing`
- `line-height`
- `text-align`
- `text-indent`
- `text-transform`
- `white-space`
- `word-spacing`

**列表相关属性**：

- `list-style`
- `list-style-type`
- `list-style-position`
- `list-style-image`

**表格相关属性**：

- `border-collapse`
- `border-spacing`
- `caption-side`
- `empty-cells`
- `table-layout`

**其他属性**：

- `visibility`
- `quotes`

这些属性通常用于文本、列表和表格的样式设置。相反，许多盒子模型相关属性（如 `margin`、`padding`、`border` 等）是不可继承的。

### 控制继承

CSS 为控制继承提供了五个特殊的通用属性值。每个 CSS 属性都接收这些值。

- [`inherit`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/inherit)设置该属性会使子元素属性和父元素相同。实际上，就是“开启继承”。
- [`initial`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/initial)将应用于选定元素的属性值设置为该属性的[初始值](https://developer.mozilla.org/zh-CN/docs/Web/CSS/initial_value)。
- [`revert`](https://developer.mozilla.org/en-US/docs/Web/CSS/revert)将应用于选定元素的属性值重置为浏览器的默认样式，而不是应用于该属性的默认值。在许多情况下，此值的作用类似于 [`unset`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/unset)。
- [`revert-layer`](https://developer.mozilla.org/en-US/docs/Web/CSS/revert-layer)将应用于选定元素的属性值重置为在上一个[层叠层](https://developer.mozilla.org/zh-CN/docs/Web/CSS/@layer)中建立的值。
- [`unset`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/unset)将属性重置为自然值，也就是如果属性是自然继承那么就是 `inherit`，否则和 `initial` 一样

### 重设所有属性

CSS 的简写属性 [`all`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/all) 可以用于同时将这些继承值中的一个应用于（几乎）所有属性。它的值可以是其中任意一个（`inherit`、`initial`、`unset` 或 `revert`）。这是一种撤销对样式所做更改的简便方法，以便回到之前已知的起点。

## 权重比

一个选择器的优先级可以说是由三个不同的值（或分量）相加，可以认为是百（ID）十（类）个（元素）——三位数的三个位数：

- **ID**：选择器中包含 ID 选择器则百位得一分。
- **类**：选择器中包含类选择器、属性选择器或者伪类则十位得一分。
- **元素**：选择器中包含元素、伪元素选择器则个位得一分。

> 通用选择器（[`*`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/Universal_selectors)）、组合符（`+`、`>`、`~`、' '）和调整优先级的选择器（[`:where()`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:where)）不会影响优先级。

否定（[`:not()`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:not)）和任意匹配（[`:is()`](https://developer.mozilla.org/zh-CN/docs/Web/CSS/:is)）伪类本身对优先级没有影响，但它们的参数则会带来影响。参数中，对优先级算法有贡献的参数的优先级的最大值将作为该伪类选择器的优先级。

| 选择器                                    | ID   | 类   | 元素 | 优先级 |
| ----------------------------------------- | ---- | ---- | ---- | ------ |
| `h1`                                      | 0    | 0    | 1    | 0-0-1  |
| `h1 + p::first-letter`                    | 0    | 0    | 3    | 0-0-3  |
| `li > a[href*="en-US"] > .inline-warning` | 0    | 2    | 2    | 0-2-2  |
| `#identifier`                             | 1    | 0    | 0    | 1-0-0  |
| `button:not(#mainBtn, .cta)`              | 1    | 0    | 1    | 1-0-1  |

### 内联样式

内联样式，即 [`style`](https://developer.mozilla.org/zh-CN/docs/Web/HTML/Global_attributes#style) 属性内的样式声明，优先于所有普通的样式，无论其优先级如何。这样的声明没有选择器，但它们的优先级可以理解为 1-0-0-0；即无论选择器中有多少个 ID，它总是比其他任何优先级的权重都要高。

### !important

有一个特殊的 CSS 可以用来覆盖所有上面所有优先级计算，不过需要很小心的使用——`!important`。用于修改特定属性的值，能够覆盖普通规则的层叠。

### 覆盖声明的顺序

相互冲突的声明将按以下顺序应用，后一种声明将覆盖前一种声明：

1. 用户代理样式表中的声明（例如，浏览器的默认样式，在没有设置其他样式时使用）。
2. 用户样式表中的常规声明（由用户设置的自定义样式）。
3. 作者样式表中的常规声明（这些是我们 web 开发人员设置的样式）。
4. 作者样式表中的 `!important` 声明
5. 用户样式表中的 `!important` 声明
6. 用户代理样式表中的 `!important` 声明

### 级联层的顺序]

尽管[级联层](https://developer.mozilla.org/zh-CN/docs/Web/CSS/@layer)属于高级的主题，你可能不会立刻使用此特性，但了解层是如何级联的非常重要。

在级联层中声明 CSS 是，优先级的顺序由声明层的顺序来决定。在任何层之外声明的 CSS 样式会被按声明的顺序组合在一起，形成一个未命名的层，它会被当作最后声明的层。对于存在冲突的常规（没有 `!important` 声明）样式，后面的层比先前定义的层的优先级高。但对于带有 `!important` 标记的样式，其顺序相反——先前的层中的 important 样式比后面的层以及为在层中声明的 important 样式优先级要高。但内联样式比所有作者定义的样式的优先级都要高，不受级联层规则的影响。

```HTML
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Document</title>
    <style>
      @layer firstLayer, secondLayer;

      p {
        /* 0-0-1 */
        background-color: red;
        color: grey !important;
        border: 5px inset purple;
      }
      p#addSpecificity {
        /* 1-0-1 */
        border-style: solid !important;
      }

      @layer firstLayer {
        #addSpecificity {
          /* 1-0-0 */
          background-color: blue;
          color: white !important;
          border-width: 5px;
          border-style: dashed !important;
        }
      }

      @layer secondLayer {
        p#addSpecificity {
          /* 1-0-1 */
          background-color: green;
          color: orange !important;
          border-width: 10px;
          border-style: dotted !important;
        }
      }
    </style>
  </head>
  <body>
    <p id="addSpecificity">我是隆海,乐以忘优，平安是福</p>
  </body>
</html>
```

![image-20241009182725147](../../assets/image-20241009182725147.png)

红色背景是没有申明层，优先级最高，分别引入了层firstLayer，secondLayer，firstLayer加了  `color: white !important;`执行，

boder的颜色是没有分层的purple，宽度是没有分层5px，形状是firstLayer的` border-style: dashed !important;`