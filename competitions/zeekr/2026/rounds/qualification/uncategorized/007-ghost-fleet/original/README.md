### Ghost Fleet

> 一次旧车联网平台迁移后，部分隐藏车队记录没有进入正式资产清单。事后审计只找到 5 张冷存档恢复碎片、一份残缺底盘标签、一份托管记录和一条代理租户提示。GEELY{<sha256_hex>}十六进制提交

Hint:

> `archive_policy.png` 要求：
>
> - 左上校准点为实心；
> - 右上校准点为空心；
> - `PARITY` 点等于所有数据点的异或。

> 其 ASCII 后直接拼接 16 字节密钥：
> ascii("ops_shadow|xxxxxx|xxxxxx")
> || bytes.fromhex("xxxxxxxxxxxxxxxx")