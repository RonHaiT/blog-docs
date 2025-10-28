## csharp环境命令

### 帮助命令

```bash
dotnet new console -h
dotnet help new
```



创建项目,创建项目目录执行以下命令

```bash
默认net的版本创建
dotnet new console

# 指定版本创建
dotnet new console -f net8.0
#查看创建帮助
dotnet new console -h
# 创建相关文件夹
dotnet new console -o Net8Demo
donet run
```

查看可以创建的项目

老的版本是`dotnet new -l`

新版本是`dotnet new list`

```bash
➜  net8demo dotnet new list
这些模板已匹配你的输入:

模板名                                   短名称                      语言        标记
---------------------------------------  --------------------------  ----------  --------------------------
API 控制器                               apicontroller               [C#]        Web/ASP.NET
ASP.NET Core gRPC 服务                   grpc                        [C#]        Web/gRPC/API/Service
ASP.NET Core Web API                     webapi                      [C#],F#     Web/Web API/API/Service
ASP.NET Core Web API (native AOT)        webapiaot                   [C#]        Web/Web API/API/Service
ASP.NET Core Web 应用                    webapp,razor                [C#]        Web/MVC/Razor Pages
ASP.NET Core Web 应用(模型-视图-控制器)  mvc                         [C#],F#     Web/MVC
ASP.NET Core 空                          web                         [C#],F#     Web/Empty
Blazor Web 应用                          blazor                      [C#]        Web/Blazor/WebAssembly
Blazor WebAssembly 独立应用              blazorwasm                  [C#]        Web/Blazor/WebAssembly/PWA
dotnet gitignore 文件                    gitignore,.gitignore                    Config
Dotnet 本地工具清单文件                  tool-manifest                           Config
EditorConfig 文件                        editorconfig,.editorconfig              Config
global.json file                         globaljson,global.json                  Config
MSBuild Directory.Build.props 文件       buildprops                              MSBuild/props
MSBuild Directory.Build.targets 文件     buildtargets                            MSBuild/props
MSBuild Directory.Packages.props 文件    packagesprops                           MSBuild/packages/props/CPM
MSTest Playwright 测试项目               mstest-playwright           [C#]        Test/MSTest/Playwright
MSTest 测试类                            mstest-class                [C#],F#,VB  Test/MSTest
MSTest 测试项目                          mstest                      [C#],F#,VB  Test/MSTest
MVC ViewImports                          viewimports                 [C#]        Web/ASP.NET
MVC ViewStart                            viewstart                   [C#]        Web/ASP.NET
MVC 控制器                               mvccontroller               [C#]        Web/ASP.NET
NuGet 配置                               nugetconfig,nuget.config                Config
NUnit 3 测试项                           nunit-test                  [C#],F#,VB  Test/NUnit
NUnit 3 测试项目                         nunit                       [C#],F#,VB  Test/NUnit
NUnit Playwright 测试项目                nunit-playwright            [C#]        Test/NUnit/Playwright
Razor 类库                               razorclasslib               [C#]        Web/Razor/Library
Razor 组件                               razorcomponent              [C#]        Web/ASP.NET
Razor 视图                               view                        [C#]        Web/ASP.NET
Razor 页面                               page                        [C#]        Web/ASP.NET
Web 配置                                 webconfig                               Config
xUnit 测试项目                           xunit                       [C#],F#,VB  Test/xUnit
协议缓冲区文件                           proto                                   Web/gRPC
控制台应用                               console                     [C#],F#,VB  Common/Console
类库                                     classlib                    [C#],F#,VB  Common/Library
解决方案文件                             sln,solution                            Solution
辅助角色服务                             worker                      [C#],F#     Common/Worker/Web
```

查看sdk

```bash
➜  firstcsharp dotnet --list-sdks
8.0.403 [/usr/local/share/dotnet/sdk]
9.0.101 [/usr/local/share/dotnet/sdk
```

查看安装目录

```bash
➜  firstcsharp dotnet --list-runtimes
Microsoft.AspNetCore.App 8.0.10 [/usr/local/share/dotnet/shared/Microsoft.AspNetCore.App]
Microsoft.AspNetCore.App 9.0.0 [/usr/local/share/dotnet/shared/Microsoft.AspNetCore.App]
Microsoft.NETCore.App 8.0.10 [/usr/local/share/dotnet/shared/Microsoft.NETCore.App]
Microsoft.NETCore.App 9.0.0 [/usr/local/share/dotnet/shared/Microsoft.NETCore.App]
```

删除sdk

```bash
需要安装dotnet-core-uninstall工具
执行命令删除所有的sdk
 dotnet-core-uninstall remove --all-previews-but-lastest --sdk
```



## 命名空间

.net6及以上版本，当项目只有一个命名空间时可以不用{}

```c#
namespace Person;

public class Program
{
    static void Main(string[] args)
    {
        Console.WriteLine("Hello, World!");
    }
}
```

## 注释

在csharp中有三种注释

- 单选注释

  //

- 多行注释

  ```c#
  /* 内容 */
  ```

- 文档注释

  ```c#
  ///
  /// 文档注释
  ///
  ```

  

  ## 输入输出

  ```c#
  ```

  