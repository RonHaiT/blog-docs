module.exports = {
  base: "/",
  title: "旅途人生",
  description: "旅途人生的个人站点",
  //支持markdown
  markdown: {
    lineNumbers: true, //显示行号
  },
  //移动端优化
  head: [
    [
      "meta",
      {
        name: "viewport",
        content: "width=device-width,initial-scale=1,user-scalable=no",
      },
    ],
  ],
  //浏览器标题icon
  head: [["link", { rel: "icon", href: "/favicon.ico" }]],
  // 自动生成侧边栏的导航
  sidebar: "auto",
  //最后一次更新时间
  lastUpdated: "最后一次更新：",
  // 主题配置
  themeConfig: {
    search: true,
    //自动生成侧边栏
    "/zh/": {
      sidebar: "auto",
    },
    searchMaxSuggestions: 10,

    //嵌套的标题链接
    sidebarDepth: 2,
    nav: [
      {
        text: "前端开发",
        items: [
          { text: "CSS", link: "/css/01css概述" },
          { text: "HTML", link: "/html/02html文档结构" },
          { text: "小程序", link: "/wechat/使用less开发微信小程序" },
        ],
      },
      {
        text: "后端开发",
        items: [
          { text: "Mysql", link: "/mysql/01mysql安装" },
          { text: "Python", link: "/python/python数据类型" },
        ],
      },
      {
        text: "开发环境",
        items: [
          { text: "Windows", link: "/windows/环境变量" },
          { text: "Mac", link: "/mac/mac" },
          { text: "Linux", link: "/linux/01linux目录" },
          { text: "Python", link: "/ide/py安装" },
          { text: "Flutter", link: "/fluter/mac" },
          { text: "ReactNative", link: "/ide/reactnative" },
        ],
      },
      {
        text: "开发工具",
        items: [
          { text: "Pycharm", link: "/tools/pycharm" },
          { text: "Vscode", link: "/tools/vscode" },
          { text: "Docker", link: "/docker/01安装及基础配置" },
          { text: "Webpack", link: "/webpack/webpack" },
          { text: "Markdown", link: "/markdown/图床设置" },
          { text: "Git", link: "/git/git" },
        ],
      },
      {
        text: "联系站长",
        items: [
          { text: "gitee", link: "https://gitee.com/pythl", target: "_blank" },
          {
            text: "github",
            link: "https://github.com/pythl",
            target: "_blank",
          },
          // { text: "关于我", link: "/about/" },
        ],
      },
    ],

    sidebar: {
      "/css/": [
        {
          title: "概述", // 必要的
          path: "/css/01css概述", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "选择器", // 必要的
          path: "/css/02css选择器", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "尺寸",
          path: "/css/03css尺寸",
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "颜色",
          path: "/css/04css颜色",
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "边框",
          path: "/css/05css边框",
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "元素分类",
          path: "/css/06css元素分类",
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "溢出",
          path: "/css/07css溢出",
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "圆角",
          path: "/css/08css圆角",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "阴影",
          path: "/css/09css阴影",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "轮廓",
          path: "/css/10css轮廓",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "盒子模型",
          path: "/css/11css盒子模型",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "背景",
          path: "/css/12css背景",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "渐变",
          path: "/css/13css渐变",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "文本格式化",
          path: "/css/14css文本格式化",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "表格样式",
          path: "/css/15css表格样式",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "浮动布局",
          path: "/css/16css浮动布局",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "显示隐藏",
          path: "/css/17css显示隐藏",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "垂直对齐样式",
          path: "/css/18css垂直对齐方式",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "列表样式",
          path: "/css/19css列表样式",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "光标设置",
          path: "/css/20css光标设置",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "定位",
          path: "/css/21css定位",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "复杂选择器",
          path: "/css/22css复杂选择器",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "弹性布局",
          path: "/css/23css弹性布局",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "过渡",
          path: "/css/24css过渡",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "变化",
          path: "/css/25css变化",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "动画",
          path: "/css/26css动画",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "优化",
          path: "/css/27css优化",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "响应式布局",
          path: "/css/28css响应式布局",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "CSS蒙版",
          path: "/css/cssmask",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "CSS居中实现",
          path: "/css/css居中方式",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "rem适配",
          path: "/css/rem适配",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "重置样式",
          path: "/css/reset",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "SASS",
          path: "/css/sass",
          collapsable: true, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/html/": [
        {
          title: "HTML前言", // 必要的
          path: "/html/00前言", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "HTML文档结构", // 必要的
          path: "/html/02html文档结构", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "基本标签", // 必要的
          path: "/html/03html基本标签", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "HTML新标签", // 必要的
          path: "/html/04html新标签", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/mysql/": [
        {
          title: "mysql安装", // 必要的
          path: "/mysql/01mysql安装", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "关于密码", // 必要的
          path: "/mysql/02关于密码", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "用户管理及授权", // 必要的
          path: "/mysql/03用户管理及授权", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "数据库操作", // 必要的
          path: "/mysql/04数据库操作", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "必备SQL语句", // 必要的
          path: "/mysql/05必备SQL语句", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "数据表索引", // 必要的
          path: "/mysql/06索引", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "数据库事务", // 必要的
          path: "/mysql/07事务", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "数据库连接池", // 必要的
          path: "/mysql/08数据库连接池", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/python/": [
        {
          title: "python基础", // 必要的
          path: "/python/python数据类型", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "Pymysql", // 必要的
          path: "/python/pymysql", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/linux/": [
        {
          title: "Linux目录", // 必要的
          path: "/linux/01linux目录", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "帮助命令", // 必要的
          path: "/linux/02帮助命令", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "文件操作", // 必要的
          path: "/linux/03文件操作", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "用户权限管理", // 必要的
          path: "/linux/04用户权限", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "系统相关", // 必要的
          path: "/linux/05系统相关", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },

        {
          title: "帐号管理", // 必要的
          path: "/linux/06帐号管理", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "远程管理", // 必要的
          path: "/linux/07远程管理", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "其它命令", // 必要的
          path: "/linux/08其它命令", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/windows/": [
        {
          title: "其它命令", // 必要的
          path: "/windows/环境变量", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/mac/": [
        {
          title: "常用命令", // 必要的
          path: "/mac/mac", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "更换Python版本", // 必要的
          path: "/mac/python", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/fluter/": [
        {
          title: "Fluter-Mac版", // 必要的
          path: "/fluter/mac", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "Fluter-Windows版", // 必要的
          path: "/fluter/windows", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/ide/": [
        {
          title: "Python安装", // 必要的
          path: "/ide/py安装", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "ReactNative", // 必要的
          path: "/ide/reactnative", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/tools/": [
        {
          title: "Pycharm安装", // 必要的
          path: "/tools/pycharm", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "vscode常用快捷键", // 必要的
          path: "/tools/vscode", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/docker/": [
        {
          title: "安装及基础配置", // 必要的
          path: "/docker/01安装及基础配置", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "常用命令", // 必要的
          path: "/docker/02常用命令", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "镜像命令", // 必要的
          path: "/docker/03镜像命令", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
        {
          title: "容器命令", // 必要的
          path: "/docker/04容器命令", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/git/": [
        {
          title: "Git", // 必要的
          path: "/git/git", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/markdown/": [
        {
          title: "图床设置", // 必要的
          path: "/markdown/图床设置", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/wechat/": [
        {
          title: "使用less开发小程序", // 必要的
          path: "/wechat/使用less开发微信小程序", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
      "/webpack/": [
        {
          title: "webpack", // 必要的
          path: "/webpack/webpack", // 可选的, 标题的跳转链接，应为绝对路径且必须存在
          collapsable: false, // 可选的, 默认值是 true,
          trsidebarDepth: 2, // 可选的, 默认值是 1
        },
      ],
    },
  },
};
