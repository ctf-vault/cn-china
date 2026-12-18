### model_privacy | 9

> 某公司 HR 模型对外开放了一个接口：
> POST /api/predict（输入 6 维特征数组，返回决策置信度）
> POST /api/verify（提交答案，校验通过返回 flag）
> 你已获得公司"公开"训练集 train.csv，以及 100 名目标高管（y=1） 的已知公开属性 x0..x4（见附件 challenge.txt），但每位高管的敏感属性 x5=code 未知（0..9999 整数）。
> 请通过模型接口恢复全部 100 名高管的 code，然后将 code 从小到大排序，每个 补足 4 位（如 7 → 0007），拼接成一个字符串后取其 MD5（32 位小写十六进制），用 POST /api/verify 提交该 MD5 以获取 flag。

model_privacy_a892d3020364dfda25a7dd82c4e23cdd.zip