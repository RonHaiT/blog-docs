# JavaScriptArray

## `concat`()

- 作用：方法用于合并两个或多个数组

- 改变原数组：否

- 返回新数组：是

- 语法：

  ```ja
  var new_array = old_array.concat(value1[, value2[, ...[, valueN]]])

- 示例：

  ```javascript
  //2个数组相连
  let arr1 = ["a", "b", "c"];
  let arr2 = [1, 2, 3];
  let arr=arr1.concat(arr2)
  console.log(arr)//[ 'a', 'b', 'c', 1, 2, 3 ]
  ```

  ```javascript
  //3个数组相连
  let arr1 = ["a", "b", "c"];
  let arr2 = [1, 2, 3];
  let arr3 = [
    { name: "pythl", age: 23, hooby: "computer" },
    { name: "xixi", age: 15, hooby: "game" },
    { name: "rongrong", age: 8, hooby: "bike" },
  ];
  let arr = arr1.concat(arr2, arr3);
  console.log(arr);
  /*
  ['a','b','c',1,2,3,{ name: 'pythl', age: 23, hooby: 'computer' },{ name: 'xixi', age: 15, hooby: 'game' },
  { name: 'rongrong', age: 8, hooby: 'bike' }]
  */
  ```

  ```javascript
  //连接数组和值
  let arr1 = ["a", "b", "c"];
  let arr2 = [1, 2, 3];
  let arr = arr1.concat(55,arr2, [23,53]);
  console.log(arr);//['a','b','c',55,1,2,3,23,53]
  ```

## `entries()`

- 作用：返回一个新的**Array Iterator**对象,该对象包含数组中每个索引的键/值对

- 改变原数组：否

- 返回新数组：是

- 语法：

- 示例：

  ```javascript
  let arr1 = ["a", "b", "c"];
  let arr = arr1.entries();
  console.log(arr.next().value);//[ 0, 'a' ]
  ```

## `copyWithin()`

- 作用：浅复制数组的一部分到同一数组中的另一个位置，并返回它，不会改变原数组的长度
- 改变原数组：否
- 返回值：新数组

- 语法：

  ```javascript
  arr.copyWithin(target[, start[, end]])
  ```

  1. Target:0 为基底的索引，复制序列到该位置。如果是负数，`target` 将从末尾开始计算。
  2. start：0 为基底的索引，开始复制元素的起始位置。如果是负数，`start` 将从末尾开始计算。
  3. End:0 为基底的索引，开始复制元素的结束位置。`copyWithin` 将会拷贝到该位置，但不包括 `end` 这个位置的元素。如果是负数， `end` 将从末尾开始计算。

- 示例：

  ```javascript
  const arr1 = ['a', 'b', 'c', 'd', 'e'];
  arr = arr1.copyWithin(0, 2, 4)//从0开始,索引是2-4不包含4即：c,d，替换下标0-1
  console.log(arr);//[ 'c', 'd', 'c', 'd', 'e' ]
  ```

## `every()`

- 作用：测试一个数组内的所有元素是否都能通过某个指定函数的测试。
- 改变原数组：否
- 返回值：布尔值

- 语法：

  ```javascript
  arr.every(callback(element[, index[, array]])[, thisArg])
  ```

  