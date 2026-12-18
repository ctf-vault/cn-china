### 数据安全4

**数据安全 解题数：67**

> 敏感数据识别，小明发现了一段乱序文本中混杂了PhoneNo，IMEI，IPv4，email四种数据类型。请你对其进行数据清洗。按照从上往下，从左往右的顺序分别提取PhoneNo，IMEI，IPv4，email四种数据类型，并分别拼接为字符串。将其分别md5后的值进行再次拼接后进行md5，作为flag提交。
>
> 例子：
>
> PhoneNo:18500000000，18523130201
>
> IMEI：535209652769093 535209652761243
>
> IPv4：1.1.1.1 8.8.8.8
>
> Email:[1111@qq.com](mailto:1111@qq.com) [2222@qq.com](mailto:2222@qq.com)
>
> 分别进行拼接
>
> ```less
> PhoneNo-->md5(1850000000018523130201)-->6d2c199df697d35bc656c951dfcd4a33
> IMEI-->md5(535209652769093535209652761243)-->b398caf154d248f56996fac704bd2a32
> IPv4-->md5(1.1.1.18.8.8.8)-->be11df755d003e1401f5831a5d1440ad
> Email-->md5(1111@qq.com2222@qq.com)10dfd7f442eedc5b33cb26f5927b7ce3
> 
> 最终拼接
> flag-->md5(6d2c199df697d35bc656c951dfcd4a33b398caf154d248f56996fac704bd2a32be11df755d003e1401f5831a5d1440ad10dfd7f442eedc5b33cb26f5927b7ce3)--->320e15d80e1944424a109312f2aefb13
> flag{320e15d80e1944424a109312f2aefb13}
> ```
>