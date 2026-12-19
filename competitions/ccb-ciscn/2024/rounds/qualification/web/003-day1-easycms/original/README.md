### Day1 easycms

题目内容：

简单的cms，可以扫扫看？

提示1： /flag.php：

```php
if($_SERVER["REMOTE_ADDR"] != "127.0.0.1"){
   echo "Just input 'cmd' From 127.0.0.1";
   return;
}else{
   system($_GET['cmd']);
}
```

提示2：github找一下源码?