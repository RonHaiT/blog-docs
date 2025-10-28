## Dart介绍

    Dart是由谷歌开发的计算机编程语言,它可以被用于web、服务器、移动应用 和物联网等领域的开发。
    
    Dart诞生于2011年，号称要取代JavaScript。但是过去的几年中一直不温不火。直到Flutter的出现现在被人们重新重视。
    
    要学Flutter的话我们必须首先得会Dart。
    
    官网：https://dart.dev/

## Dart环境搭建

  要在我们本地开发Dart程序的话首先需要安装Dart Sdk

  官方文档：https://dart.dev/get-dart


    windows(推荐):
      
        http://www.gekorm.com/dart-windows/
    
    mac：
    
        如果mac电脑没有安装brew这个工具首先第一步需要安装它：  https://brew.sh/
    
        brew tap dart-lang/dart
        
        brew install dart

## 入口函数

```dart
/*
 入口方法的两种定义方式
  main(){
    print('你好dart');
  }
  
*/

///这也是一个注释

//表示main方法没有返回值
void main(){
 print('你好dart');
}
```

## 变量

Dart的命名规则：

    1、变量名称必须由数字、字母、下划线和美元符($)组成。
    2.注意：标识符开头不能是数字
    3.标识符不能是保留字和关键字。   
    4.变量的名字是区分大小写的如: age和Age是不同的变量。在实际的运用中,也建议,不要用一个单词大小写区分两个变量。
    5、标识符(变量名称)一定要见名思意 ：变量名称建议用名词，方法名称建议用动词  

dart是一个强大的脚本类语言，可以不预先定义变量类型 ，自动会类型推倒

dart中定义变量可以通过var关键字可以通过类型来申明变量

注意： var 后就不要写类型 ，  写了类型 不要var   两者都写   var  a int  = 5;  报错

Dart 常量：   final 和 const修饰符  

```dart
const值不变 一开始就得赋值
final 可以开始不赋值 只能赋一次 ; 而final不仅有const的编译时常量的特性，最重要的它是运行时常量，并且final是惰性初始化，即在运行时第一次使用前才初始化
```

永远不改量的量，请使用final或const修饰它，而不是使用var或其他变量类型。

```dart
final name = 'Bob'; // Without a type annotation
final String nickname = 'Bobby';
const bar = 1000000; // Unit of pressure (dynes/cm2)
const double atm = 1.01325 * bar; // Standard atmosphere
```

## 数据类型

常用数据类型：

-  Numbers（数值）:
   int
  double

- Strings（字符串）
  String

- Booleans(布尔)
  bool

- List（数组）
   在Dart中，数组是列表对象，所以大多数人只是称它们为列表

- Maps（字典）
  通常来说，Map 是一个键值对相关的对象。 键和值可以是任何类型的对象。每个 键 只出现一次， 而一个值则可以出现多次

-   项目中用不到的数据类型 （用不到）：
  Runes 
  Rune是UTF-32编码的字符串。它可以通过文字转换成符号表情或者代表特定的文字。

- Symbols

  Symbol对象表示在Dart程序中声明的运算符或标识符。您可能永远不需要使用符号，但它们对于按名称引用标识符的API非常有用，因为缩小会更改标识符名称而不会更改标识符符号。要获取标识符的符号，请使用符号文字，它只是＃后跟标识符

### 字符串类型

String:字符串类型,' xx',"xx","""xx""",'''xxx'''包裹的字符

字符串拼接

```dart
String str1='你好';
String str2='Dart';
//两种方式
print(str1 + str2);  
print(str1 +" "+ str2);
```

### 数值类型

int:整数

double:即可以是浮点数也可以是整数

```dart
//1、int   必须是整型
int a=123;
a=45;
print(a);
//2、double  既可以是整型 也可是浮点型
double b=23.5;
b=24;
print(b);
//3、运算符
// + - * / %
var c=a+b;
print(c);
```

### 布尔类型

bool:布尔类型true或false

### List集合类型

```dart
void main() {
//1、第一种定义List的方式
var l1=["张三",20,true];
//2、第二种定义List的方式 指定类型
var l2=<String>["张三","李四"];
var l3 = <int>[12, 30];
//3、第三种定义List的方式  增加数据 ,通过[]创建的集合它的容量可以变化
var l4 = [];
l4.add("张三");
l4.add("李四");
l4.add(20);
//4、第四种定义List的方式
//var l6=new List();  //在新版本的dart里面没法使用这个方法了
var l6=List.filled(2, "");  //创建一个固定长度的集合
print(l6);
print(l6[0]);
// l6[0]="张三";   //修改集合的内容
// l6[1]="李四";
// print(l6);  //[张三, 李四]
// l6.add("王五");  //错误写法  通过List.filled创建的集合长度是固定  没法增加数据
// var l7=<String>["张三","李四"];
// print(l7.length);  //2
// l7.length=0;  //可以改变的
// print(l7);  //[]
}
```

### Maps字典类型

两种定义方式:

```dart
void main(List<String> args) {
  var person = {
    "name": "张三",
    "age": 23,
  };
  print(person);
  var p = new Map();
  p["name"] = "李四";
  p["age"] = 20;
  print(p);
}
```

### 类型判断

```dart
void main(){
  // var str='1234';
  // if(str is String){
  //   print('是string类型');
  // }else if(str is int){
  //    print('int');
  // }else{
  //    print('其他类型');
  // }
  var str=123;
  if(str is String){
    print('是string类型');
  }else if(str is int){
     print('int');
  }else{
     print('其他类型');
  }
}
```

## 运算符

### 算术运算符

+ - *    /     ~/ (取整)     %（取余）

### 关系运算符

  ==    ！=   >    <    >=    <=

### 逻辑运算符

!  &&   ||

### 赋值运算符

基础赋值运算符   =   ??=
复合赋值运算符   +=  -=  *=   /=   %=  ~/=

###  条件表达式 

- if  else   switch case 
- 三目运算符
- ??运算符：

```dart
bool flag=false;
String c=flag?'我是true':'我是false';
print(c);
```

### 字符串转换数值类型

- Number与String类型之间的转换

  ```dart
  Number类型转换成String类型 toString()
  tring类型转成Number类型  int.parse()
  ```

- 其他类型转换成Booleans类型

  ```dart
  isEmpty:判断字符串是否为空
  ```

## List

    常用属性：
        length          长度
        reversed        翻转
        isEmpty         是否为空
        isNotEmpty      是否不为空

    常用方法：  
        add         增加
        addAll      拼接数组
        indexOf     查找  传入具体值
        remove      删除  传入具体值
        removeAt    删除  传入索引值
        fillRange   修改   
        insert(index,value);            指定位置插入    
        insertAll(index,list)           指定位置插入List
        toList()    其他类型转换成List  
        join()      List转换成字符串
        split()     字符串转化成List
        方法:
        forEach   
        map
        where
        any
        every

## Set

用它最主要的功能就是去除数组重复内容

Set是没有顺序且不能重复的集合，所以不能通过索引去获取值

```dart

void main(){
  // var s=new Set();
  // s.add('香蕉');
  // s.add('苹果');
  // s.add('苹果');
  // print(s);   //{香蕉, 苹果}
  // print(s.toList()); 
  List myList=['香蕉','苹果','西瓜','香蕉','苹果','香蕉','苹果'];
  var s=new Set();
  s.addAll(myList);
  print(s);
  print(s.toList());
}
```

## Maps

    常用属性：
        keys            获取所有的key值
        values          获取所有的value值
        isEmpty         是否为空

    常用方法:
        remove(key)     删除指定key的数据
        addAll({...})   合并映射  给映射内增加属性
        containsValue   查看映射内的值  返回true/false
        forEach   
        map
        where
        any
        every

方法