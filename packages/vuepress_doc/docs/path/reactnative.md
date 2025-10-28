# ReactNative 环境配置

## Mac版

安装react native0.66版本

[官方安装说明](https://www.react-native.cn/docs/0.66/environment-setup)

### IOS环境配置

1. 安装`node.js`，其版本是否在 v12 以上

2. 安装`watchman`

   安装时老提示错误，按照[官方地址](https://facebook.github.io/watchman/docs/install.html)升级`brew`，安装成功

```javascript
$ brew update
$ brew install watchman
```

3. 安装yarn

   `npm install -g yarn`

4. 安装`Xcode`及`Command Line Tools`

5. 安装`CocoaPods`，以下方式2选一

   ```javascript
   sudo gem install cocoapods
   brew install cocoapods #M1芯片推荐此方法
   ```

6. 创建新项目：`npx react-native init firstNative --version 0.66`

- 问题：

  ```javascript
  ✔ Downloading template
  ✔ Copying template
  ✔ Processing template
  ✖ Installing CocoaPods dependencies (this may take a few minutes)
  ✖ Installing CocoaPods dependencies (this may take a few minutes)
  error Error: Failed to install CocoaPods dependencies for iOS project, which is required by this template.
  Please try again manually: "cd ./firstnative/ios && pod install".
  CocoaPods documentation: https://cocoapods.org/
  
  ```

- 解决

  1. `cd firstNative/ios`

  2. `cd ./firstNative/ios`终端切到ios文件下输入`pod install`报错，

     ```javascript
     Installing CocoaAsyncSocket (7.6.5)
     
     [!] Error installing CocoaAsyncSocket
     [!] /usr/bin/git clone https://github.com/robbiehanson/CocoaAsyncSocket.git /var/folders/t4/h58y69652vb9qkzg5qhjshvw0000gn/T/d20210711-71074-y7ms3g --template= --single-branch --depth 1 --branch 7.6.5
     
     Cloning into '/var/folders/t4/h58y69652vb9qkzg5qhjshvw0000gn/T/d20210711-71074-y7ms3g'...
     fatal: unable to access 'https://github.com/robbiehanson/CocoaAsyncSocket.git/': LibreSSL SSL_connect: SSL_ERROR_SYSCALL in connection to github.com:443 
     ```

  3. [参照办法](https://www.jianshu.com/p/9b543b9aa387)终端执行`pod repo`找到path路径：`/Users/thell/.cocoapods/repos/trunk` `specs`搜索`CocoaAsyncSocket`找到`7.6.5`查看配置文件是正常github的源，方法无效

  4. 切换代理安装成功,切换网络多试几次。

  5. 启动项目，成功！


### Android环境配置

1. 安装`node.js`，其版本是否在 v12 以上

2. 安装`watchman`

   ```
   brew install node
   brew install watchman
   ```

3. 安装`yarn`  

   ```javascript
   $ npm install -g yarn
   ```

4. 安装JDK，官方推荐使用Homebrew来安装JDK`网络很重要` 查看JDK版本：`javac -version`

   ```javascript
   $ brew install adoptopenjdk/openjdk/adoptopenjdk8
   ```

   切换淘宝源

   ```bash
   # 使用nrm工具切换淘宝源
   npx nrm use taobao
   
   # 如果之后需要切换回官方源可使用
   npx nrm use npm
   ```

5. 安装Android studio ，[官方地址](https://developer.android.google.cn/studio)，[安装步骤参照](https://www.jianshu.com/p/2d1357203f09)

   在 SDK Manager 中选择"SDK Platforms"选项卡，然后在右下角勾选"Show Package Details"。展开`Android 10 (Q)`选项，

   1. `Android SDK Platform 29`
   2. `Intel x86 Atom_64 System Image`

   然后点击"SDK Tools"选项卡，同样勾中右下角的"Show Package Details"。展开"Android SDK Build-Tools"选项，确保选中了 React Native 所必须的`29.0.2`版本。你可以同时安装多个其他版本。

   还是在"SDK Tools"选项卡，点击"NDK (Side by side)"，同样勾中右下角的"Show Package Details"，选择`20.1.5948944`版本。最后再勾选上"Android SDK Command-line Tools (latest)"。

6. 配置ANDROID_HOME环境变量

   你可以在 Android Studio 的"Preferences"菜单中查看 SDK 的真实路径，具体是**Appearance & Behavior** → **System Settings** → **Android SDK**

   ```
   # 如果你不是通过Android Studio安装的sdk，则其路径可能不同，请自行确定清楚
   export ANDROID_HOME=$HOME/Library/Android/sdk
   export PATH=$PATH:$ANDROID_HOME/emulator
   export PATH=$PATH:$ANDROID_HOME/tools
   export PATH=$PATH:$ANDROID_HOME/tools/bin
   export PATH=$PATH:$ANDROID_HOME/platform-tools
   ```

   1. 查看JDK配置是否正确

      使用`source $HOME/.zshrc`命令来使环境变量设置立即生效（否则重启后才生效）。可以使用`echo $ANDROID_HOME`检查此变量是否已正确设置。

   2. 运行项目 `yarn android`

      ```javascript
      error Failed to install the app. Make sure you have the Android development environment set up: https://reactnative.dev/docs/environment-setup.
      Error: Command failed: ./gradlew app:installDebug -PreactNativeDevServerPort=8081
      The operation couldn’t be completed. Unable to locate a Java Runtime.
      Please visit http://www.java.com for information on installing Java.
      ```

      以上错误是因为未安装JDK，`brew install adoptopenjdk/openjdk/adoptopenjdk8`失败导致，重新安装启动成功

7. 更改android配置文件`build.gradle`中和ext对应版本和安装时保持一致

   ```bash
   // Top-level build file where you can add configuration options common to all sub-projects/modules.
   
   buildscript {
       ext {
           buildToolsVersion = "29.0.2"
           minSdkVersion = 21
           compileSdkVersion = 29
           targetSdkVersion = 29
           // ndkVersion = "21.4.7075529"
           ndkVersion = "20.1.5948944"
       }
       repositories {
           google()
           mavenCentral()
       }
       dependencies {
           classpath("com.android.tools.build:gradle:4.2.2")
           // NOTE: Do not place your application dependencies here; they belong
           // in the individual module build.gradle files
       }
   }
   
   allprojects {
       repositories {
           mavenCentral()
           mavenLocal()
           maven {
               // All of React Native (JS, Obj-C sources, Android binaries) is installed from npm
               url("$rootDir/../node_modules/react-native/android")
           }
           maven {
               // Android JSC is installed from npm
               url("$rootDir/../node_modules/jsc-android/dist")
           }
   
           google()
           maven { url 'https://www.jitpack.io' }
       }
   }
   ```

   

   ![image-20220711160919212](https://img.pythl.com/doc/image-20220711160919212.png)

### Yarn android报错

[解法办法参考](https://blog.csdn.net/GUO_NULL192/article/details/119649802)

![image-20220711155230049](https://img.pythl.com/doc/image-20220711155230049.png)

- mac使用如下命令快速找到java jdk路径：

  ```bash
  /usr/libexec/java_home -V
  ```

- 会显示两个路径：

  ```bash
  ➜  android  /usr/libexec/java_home -V
  
  Matching Java Virtual Machines (2):
      1.8.333.02 (x86_64) "Oracle Corporation" - "Java" /Library/Internet Plug-Ins/JavaAppletPlugin.plugin/Contents/Home
      1.8.0_333 (x86_64) "Oracle Corporation" - "Java SE 8" /Library/Java/JavaVirtualMachines/jdk1.8.0_333.jdk/Contents/Home
  /Library/Internet Plug-Ins/JavaAppletPlugin.plugin/Contents/Home
  ```

  可以通过桌面前往-前往文件夹JDK路径查看两个文件夹内容和文件，将tools.jar复制到

  ```bash
  sudo cp /Library/Java/JavaVirtualMachines/jdk1.8.0_333.jdk/Contents/Home/lib/tools.jar /Library/Internet\ Plug-Ins/JavaAppletPlugin.plugin/Contents/Home/lib
  ```

  ```bash
  #查看有tools.jar的目录
  ➜  lib ls
  ant-javafx.jar dt.jar         javafx-mx.jar  orb.idl        sa-jdi.jar
  ct.sym         ir.idl         jconsole.jar   packager.jar   tools.jar
  ➜  lib pwd
  /Library/Java/JavaVirtualMachines/jdk1.8.0_333.jdk/Contents/Home/lib
  
  
  #没有tools.jar的目录
  ➜  lib pwd
  /Library/Internet Plug-Ins/JavaAppletPlugin.plugin/Contents/Home/lib
  ```

- 执行yarn android成功

  ![image-20220711155953202](https://img.pythl.com/doc/image-20220711155953202.png)

- 执行yarn ios成功,可以同时调试

  ![image-20220711160118675](https://img.pythl.com/doc/image-20220711160118675.png)

## Windows版

官方安装配置链接：[搭建开发环境 · React Native 中文网 (react-native.cn)](https://www.react-native.cn/docs/environment-setup)

### 1.安装依赖

- 必须安装的依赖有：Node、JDK 和 Android Studio。

### 2.Node安装

- 下载地址：[node.js](https://nodejs.org/en/download/releases/)

- 我选择的版本是14.176.6版本

### 3.JDK安装

下载地址：[JDK1.8](https://www.oracle.com/java/technologies/downloads/#java8-windows)

### 4.Android Studio安装