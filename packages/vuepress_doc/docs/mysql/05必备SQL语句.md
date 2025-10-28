## 条件

```sql
select * from info where age > 30;
select * from info where id > 1;
select * from info where id = 1;
select * from info where id >= 1;
select * from info where id != 1;
-- between and / and / or
select * from info where id between 2 and 4;   -- id大于等于2、且小于等于4
select * from info where name = '晚生' and age = 19;
select * from info where name = '隆海' or age = 49;
select * from info where (name = '后生' or email="pythl@foxmail.com")  and age=49;
-- in not/ in
select * from info where id in (1,4,6);
select * from info where id not in (1,4,6);
select * from info where id in (select id from depart);
```

## 通配符

Like 

```sql
-- %所有
select * from info where name like "%生%";
```

## 映射

As

```sql
select 
	id,
	name,
	666 as num,
	( select max(id) from depart ) as mid, -- max/min/sum
	( select min(id) from depart) as nid, -- max/min/sum
	age
from info;
```

## 排序

`order by asc/desc`

```sql
select * from info order by age desc; -- 倒序
select * from info order by age asc;  -- 顺序
```

## 取部分

`limit offset`

```sql
select * from info limit 3 offset 2;	-- 从位置2开始，向后获取前3数据
```

数据库表中：1000条数据。

- 第一页：`select * from info limit 10 offset 0;`
- 第二页：`select * from info limit 10 offset 10;`
- 第三页：`select * from info limit 10 offset 20;`
- 第四页：`select * from info limit 10 offset 30;`
- ...

## 分组

`group by`

```sql
select age,max(id),min(id),count(id),sum(id),avg(id) from info group by age;
```

## 左右连表

```sql
主表 left outer join 从表 on 主表.x = 从表.id 
从表 right outer join 主表 on 主表.x = 从表.id
简写可以省略outer
```

## sql执行顺序

```sql
SQL执行顺序：
    join 
    on 
    where 
    group by
    having 
    order by
    limit 
```

