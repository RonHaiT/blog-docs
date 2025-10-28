

# Jenkins

## 安装软件

## 插件管理

`Jenkins`国外官方插件地址下载速度非常慢，所以可以修改为国内插件地址

- 保存插件列表

  `Jenkins->Manage Jenkins->Manage Plugins，点击Available`

- 查看插件列表文件

  `/var/lib/jenkins/updates/default.json `

- 替换国内插件地址

  通过正则更改文件的地址为国内的地址

```bash
sed -i 's/http:\/\/updates.jenkinsci.org\/download/https:\/\/mirrors.tuna.tsinghua.edu.cn\/jenkins/g' default.json && sed -i 's/http:\/\/www.google.com/https:\/\/www.baidu.com/g' default.json
```

最后，Manage Plugins点击Advanced，把Update Site改为国内插件下载地址

`https://mirrors.tuna.tsinghua.edu.cn/jenkins/updates/update-center.json`

重启Jenkins服务后即可快速使用插件

`http://192.168.2.13:5555/restart`

## 用户权限管理

原生的权限很Low，利用Role-based Authorization Strategy 插件来管理Jenkins用户权限

### 安装插件

`Role-based Authorization Strategy`

## 更改权限配置

- `Configure Global Security` 下授权策略改为`Role-Based Strategy`

### 配置角色

全局角色、项目角色、节点角色

`Manage and Assign Roles`

`Global roles`下增加一个基本权限角色`baseRole`,赋予Overall的read权限