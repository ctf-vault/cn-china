### Delta Forge

> 一辆测试车的 ECU 收到过一个“看起来像正常升级”的固件差分包。真正可用的补丁链被混在多条诱饵记录里，manifest 又被单独加密。你需要从基线镜像和加密差分向量中重建完整的补丁链，并恢复最终固件里的安全 manifest。 flag大写 flag 格式 GEELY{DELTA_...}

Hint:

> 载体没有文件系统、magic number 或明文 manifest。真实页需要同时满足 CRC、状态、reserved marker 和 mosaic table。掩码依赖 family、page id 和 order，不能直接异或原始页数据。