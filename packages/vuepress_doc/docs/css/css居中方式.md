
## 块级+块级

`html`

```html
 <div class="side">
        <div class="middle"></div>
 </div>
```

`CSS`

```css
.side {
  width: 200px;
  height: 300px;
  text-align: center;
  border: 1px solid red;
}
.middle {
  position: relative;
  top:50%;
  left: 50%;
  width: 100px;
  height: 100px;
  transform: translate(-50%,-50%);
  background-color: royalblue;
}

```

## 块级+块级/块级+行内

`html`

```html
 <div class="side">
        <div class="middle"></div>
 </div>
```

`CSS`

```css
.side{
    display: flex;
    justify-content: center;
    align-items: center;
    width: 200px;
    height: 120px;
    background-color: blue;
}
.middle{
    width: 100px;
    height: 50px;
    background-color: salmon;
}
```

## 块级+行内

`html`

```html
<div class="side">
        <span class="middle">我是打酱油的</span>
</div>
```

`CSS`

```CSS
.side {
    width: 200px;
    height: 300px;
    line-height: 300px;
    text-align: center;
    border: 1px solid red;
  }
  .middle {
      background-color: blueviolet;
      color: white;
  }
```

`HTML`

```html
<div class="side">
        <div class="middle">我是来打酱油的</div>
    </div>
```

`CSS`

```css
.side{
    display: table;
    width: 300px;
    height: 200px;
    text-align: center;
    border: 1px solid red;
}
.middle{
    display: table-cell;
    vertical-align: middle;
    background-color: violet;
}
```

