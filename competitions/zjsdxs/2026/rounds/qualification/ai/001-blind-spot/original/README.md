## AI - Blind Spot

> 模型藏在服务器后面, 连置信度都看不到:
> - POST /start   : 领取会话 token (每个 IP 限 5 个)
> - POST /oracle  : {token, x} -> {label}  只返回 top-1 标签!
>                   每个会话限 3000 次查询
> - GET  /challenge : 源样本(类别 3) + 一张类别 7 的示例
> - POST /submit  : 提交样本 x
> 判定: L2(x − src) ≤ 1.45 且被预测为类别 7。
> 参考: 线段二分只能把你带到 ~1.9; 想达标, 得在决策边界上"行走"。

None（环境/靶机题，未提供附件下载）