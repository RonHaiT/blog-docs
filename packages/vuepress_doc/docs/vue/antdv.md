# 更改checkbox默认样式

```css
// 鼠标hover时候的颜色
/deep/ .ant-checkbox-wrapper:hover .ant-checkbox-inner,
/deep/ .ant-checkbox:hover .ant-checkbox-inner, 
/deep/ .ant-checkbox-input:focus + .ant-checkbox-inner{
   border: 2px solid #BE1E28 !important;
}
// 设置默认的颜色
/deep/ .ant-checkbox{
  .ant-checkbox-inner{
    border: 2px solid #E4E4E4;
    background-color: transparent;
  }
} 
// 设置选中的颜色
/deep/ .ant-checkbox-checked .ant-checkbox-inner,
.ant-checkbox-indeterminate .ant-checkbox-inner {
    background-color: #BE1E28;
    border: 2px solid #BE1E28;
}
```

