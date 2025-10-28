# 列表样式

- `list-style` 属性是一个简写对属性集合

- `list-style`简写，`list-style:none`去掉标识(常用)

- 分开写样式包括:

  - ```
    list-style-type
    ```

    列表标记

    - `list-style: none;`没有标记
    - `list-style: disc;`默认实心圆点
    - `list-style: circle;`空心圆点
    - `list-style: '♥';`自定义圆点

  - ```
    list-style-image
    ```

    设置列表标识为小图片

    - url()使用绝对路径或者相对路径
    - 最好放小图，图标大小无法设置

  - ```
    list-style-position
    ```

    设置标识在li的定位

    - `list-style-position: outside;`默认在li外
    - `list-style-position: inside;`默认在li里