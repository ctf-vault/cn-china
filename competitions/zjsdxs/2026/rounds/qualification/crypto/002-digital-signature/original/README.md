## Crypto - Digital Signature

> 在某次针对XXX数据签名和加密系统的攻防演习中，我探测到该系统存在两个用户user1、user2，我通过钓鱼手段获取了该系统开发人员user1的主机权限，并且从user1的终端中收集到了关于数字签名和加解密的部分源代码，其中random.c似乎是在签名中用到的一个文件，certificate.csv、message.csv、sign.csv是我从数据库中拿到的信息，分析源代码，他的实现似乎存在漏洞，你能帮我发现漏洞并解密关于user2的数据吗？