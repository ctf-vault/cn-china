### Pickle-Me-Not

> Autonomy Lab 正在准备在 ModelHub 中发布 `fleet-aux-v3` 的第 17 版。该模型通过了所有自动化质量门禁，但在仅权重策略下出现了一个意外对象引用后，一次遗留兼容性导入触发了隔离。
> 在分配的 ModelHub 信任中心工作区中审查该导入，并恢复隐藏在被隔离证据中的秘密。交接内容中包含一个受信任的参考检查点；被隔离的工件仍保留在工作区中。
> 不要仅为检查而在本地加载未知检查点。
> ----
> Autonomy Lab is preparing version 17 of `fleet-aux-v3` for release in ModelHub. The model passed every automated quality gate, but a legacy compatibility import triggered quarantine after an unexpected object reference appeared under a weights-only policy.
> Review the import in the assigned ModelHub Trust Center workspace and recover the secret hidden in the quarantined evidence. The handoff contains a trusted reference checkpoint; the quarantined artifacts remain in the workspace.
> Do not load unknown checkpoints locally just to inspect them.

**附件**:
- attachment.zip