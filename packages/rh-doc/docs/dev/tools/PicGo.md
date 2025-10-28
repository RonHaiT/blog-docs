---
title: markdown图床设置
---

# Markdown 图床设置

## 下载软件 PicGo

官方下载地址：

- Github 地址：[Release 2.3.0 · Molunerfinn/PicGo · GitHub](https://github.com/Molunerfinn/PicGo/releases/tag/v2.3.0)
- 官方地址：[PicGo (molunerfinn.com)](https://molunerfinn.com/PicGo/)

## 配置七牛云图床

- 注册七牛云：[七牛云(qiniu.com)](https://www.qiniu.com/)，完成认证
  - 注册域名，绑定域名，解析 CNAME
- 配置 PicGo

  - 第一项设定 AK：七牛云我的个人中心=>密钥管理=>AK
  - 第二项设定 SK：七牛云我的个人中心=>密钥管理=>SK
  - 第三项存储空间名：七牛云对象存储=>空间管理=>空间名
  - 第四项域名：七牛云=>CDN=>域名管理=>域名
  - 默认存储区域：[配置手册 | PicGo](https://picgo.github.io/PicGo-Doc/zh/guide/config.html#七牛图床)查看对应的值填写即可

  ![image-20231109163515517](../../assets/image-20231109163515517.png)

## 配置 Markdown

- 打开偏好设置

  ![image-20231109163543362](../../assets/image-20231109163543362.png)

- 找到图像=>上传服务设定=>选择 PicGo.app=>验证图片上传选项

  ![image-20231109163557899](../../assets/image-20231109163557899.png)

- 验证成功

- Markdown 的文档图片可以选择右键上传到 PicGo
