## `Javascript`数组方法

## 1.`concat`

- 作用：用于合并两个或多个数组。
- 改变原数组：否
- 生成新数组：是
- 改变数组长度：是
- 返回值：数组

```javascript
const array1 = ['a', 'b', 'c'];
const array2 = ['d', 'e', 'f'];
const array3 = array1.concat(array2);

console.log(array3);
// expected output: Array ["a", "b", "c", "d", "e", "f"]
```



## 2.`copyWithin`

- 作用：浅复制数组的一部分到同一数组中的另一个位置
- 改变原数组：否
- 生成新数组：否
- 改变数组长度：否
- 返回值：数组

```javascript
const array1 = ['a', 'b', 'c', 'd', 'e'];

// copy to index 0 the element at index 3
console.log(array1.copyWithin(0, 3, 4));
// expected output: Array ["d", "b", "c", "d", "e"]

// copy to index 1 all elements from index 3 to the end
console.log(array1.copyWithin(1, 3));
// expected output: Array ["d", "d", "e", "d", "e"]
```

## 3.`every`

- 作用：测试一个数组内的所有元素是否都能通过某个指定函数的测试
- 改变原数组：否
- 生成新数组：否
- 改变数组长度：否
- 返回值：布尔值

```javascript
const array1 = ['a', 'b', 'c', 'd', 'e'];

// copy to index 0 the element at index 3
console.log(array1.copyWithin(0, 3, 4));
// expected output: Array ["d", "b", "c", "d", "e"]

// copy to index 1 all elements from index 3 to the end
console.log(array1.copyWithin(1, 3));
// expected output: Array ["d", "d", "e", "d", "e"]
```

