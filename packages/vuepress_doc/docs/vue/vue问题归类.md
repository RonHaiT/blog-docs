# 路由相关

问题一

- 路由传递参数（对象写法）path是否可以结合`params`参数一起使用？

- 路由跳转传参的时候，对象的写法可以是name,path形式，但是需要注意的是path这种写法不能传`params`参数

问题二：

- 如何指定`params`参数可传可不传？

- 比如：配置路由的时候，占位了（`params`参数），但是路由跳转的时候就不传递。
  问题是：加了占位符的路径不会显示

  解决：配置的路径在占位符后面加上?号，代表`params`可传可不传 

  ```javascript
  {
      path: "/search/:keyword?",
          name: "search",
              component: Search,
                  meta: {
                      show: true,
                  },
  },
      this.$router.push({
          name: "search",
          params: { keyword: "" },
          query: { keyword: this.searchValue.toUpperCase() },
      });
  ```

  

问题三：

- `params`参数可以传递也可以不传递，但是如果传递是空串，如何解决？I

- 使用undefined解决：`params`参数可以传递、不传递（空的字符串）

问题四：

- 路由组件能不能传递props数据

- 可以，共三种方式

  路由信息添加`props:true`属性，只能传递`params`参数

  ```javascript
    {
      path: "/search/:keyword?",
      name: "search",
      component: Search,
      meta: {
        show: true,
      },
      //1. props: true,
      //2. props:{a:1,b:2},
      // 3.props:($route)=>{
      //   return {keyword:$route.query.keyword,k:$route.params.k}
      // }
    },
  ```

  

  

