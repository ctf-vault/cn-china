### ROM Mosaic

> 安全启动载体被切成十六个 0x200 字节页。真正参与 secure manifest 的页少之又少；其余页是旧版本、损坏页或诱饵页。GEELY{sha256_hex}

Hint:

> 对每页：
> share = bytes(a ^ b for a, b in zip(page[0:32], mask_for(page_id, order)))
> 五个解掩码后的份额逐字节异或得到
> sha256(canonical.encode() + manifest_secret).hexdigest()
> XXXXXXXXXXXXXXXX