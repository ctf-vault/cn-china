## Web - Pickle Me

> 小明写了一个"安全"的 pickle 加载服务, 为了防止反序列化漏洞,
> 他使用了严格白名单的 RestrictedUnpickler —— 任何 find_class 请求
> 只要不在白名单里都会被拒绝, eval/exec/os.system统统拿不到。
> 他说: "我的白名单里只有 builtins.getattr 和 os.walk,
>       这两个人畜无害, 你能拿我怎么办?"
> 请证明他是错的。flag 在 /flag。