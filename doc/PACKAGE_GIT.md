# 版本库与提交信息

## 仓库

```text
https://github.com/RoxyMax1173/-
```

## 分支

```text
master    原始 MiCode Notes 源码，只读
develop   小组集成分支
feature/maxuan-llm
feature/chenran-annotation
feature/guopeng-quality
feature/daijiaheng-maintenance
feature/liuyang-tests
```

## 当前提交

```text
master  : b6ee14d
develop : 53d51f4（最终代码和文档提交）
```

> 若后续还有文档/截图提交，以 GitHub develop 最新提交为准。

## Issues / PRs

```text
Issue #1  M-01 Notification API 兼容修复
Issue #2  M-02 便签 AI 摘要
Issue #3  M-03 复制便签正文
PR #4     M-02 AI 摘要与团队贡献记录
PR #5     陈然：泛读与核心类注释
PR #6     郭鹏：Lint 与质量分析
PR #7     代嘉恒：构建兼容与单元测试
PR #8     刘洋：复制便签与回归测试
```

## 维护任务

| 编号 | 类型 | 内容 |
|---|---|---|
| M-01 | 缺陷/兼容性 | 修复 Notification.setLatestEventInfo 在 compileSdk 34 下编译失败 |
| M-02 | 新增功能 | 便签 AI 摘要（DeepSeek） |
| M-03 | 新增功能 | 一键复制便签正文 |

## 验证

```text
gradlew assembleDebug      成功
gradlew testDebugUnitTest  2 个测试通过
Android 34 模拟器           启动/编辑/菜单/复制/AI 摘要验证通过
```
