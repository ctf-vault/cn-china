### 应急3

**应急响应 解题数：0**

> 公司有一个运维界面被黑客利用，网站收到黑客攻击，被植入了持久化webshell。应急管理员小明截获到了部分攻击发生时的流量。请你分析并回答以下问题，并把问题答案按照顺序组合成最终flag。
>
> 问题：
> 1.持久化webshell端口是多少,flag{端口号}？
>
> 2.持久化webshell的流量加密函数叫什么名称flag{函数名}？(若函数名显示为aa.bb，取bb)
>
> 3.攻击者利用持久化webshell添加恶意用户。添加的用户名是flag{用户名}？
>
> 4.通过持久化木门程序读取到的flag内容是什么？
> eg：
> 1.端口号为8080
> 2.加密函数为function
> 3.用户名为ctf
> 4.flag内容为flag{hello}
> 那么flag则为：
>
> flag{md5(8080_function_ctf_hello)}
> flag{4c0be984deab0f1a9f87710c1d7b6f58}