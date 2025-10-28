# Observer

```javascript
<script>
        data={
            money:1000,
            setMoney(money){
                this.money=money;
                //money只要被修改就调用notifyAll
                this.notifyAll()
            },
            obsevers:[],
            notifyAll(obj){
                console.log(`遍历observers`)
                this.obsevers.forEach((obj) => {
                    obj.getMoney()
                });
            }
        }
        var obj1={
            money:0,
            getMoney(){
                console.log(`obj1得知变量money被改为${data.money},并重新获取data.money`);
                this.money=data.money;
            }
        }
        var obj2={
            money:0,
            getMoney(){
                console.log(`obj2得知变量money被改为${data.money},并重新获取data.money`);
                this.money=data.money;
            }
        }
        var obj3={
            money:0,
            getMoney(){
                console.log(`obj3得知变量money被改为${data.money},并重新获取data.money`);
                this.money=data.money;
            }
        }
        data.obsevers.push(obj1);
        data.obsevers.push(obj2);
        data.obsevers.push(obj3);
        data.setMoney(200)
        console.log(obj1.money,obj2.money,obj3.money)
        data.setMoney(500)
        console.log(obj1.money,obj2.money,obj3.money)
    </script>
```

