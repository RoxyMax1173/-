# 软件工程导论作业 — 第 1 组

开源软件阅读、标注与维护：**MiCode Notes（小米便签开源版）**

## 小组

| 成员 | GitHub |
|---|---|
| 马轩（组长） | RoxyMax1173 |
| 陈然 | CR1206 |
| 郭鹏 | zgypx228 |
| 代嘉恒 | B1-ANK |
| 刘洋 | L-Y-LEARN |

## 目录

```text
01_报告/
  开源软件泛读标注和维护报告_第1组.docx
  开源软件质量分析报告_第1组.docx
  团队自评报告_第1组.xlsx

02_汇报/
  成果汇报_第1组.pptx

03_源代码/
  Android 工程（src、res、AndroidManifest.xml、Gradle 构建文件）

04_APK/
  MiCodeNotes-debug.apk

05_截图/
  模拟器运行、复制便签、AI 摘要截图

06_图表/
  架构图、用例图、类图、维护变化图

README.md
Git信息.md
```

## 版本库

```text
https://github.com/RoxyMax1173/-
master   原始小米便签源码，只读基线
develop  集成分支
```

成员分支：

```text
feature/maxuan-llm
feature/chenran-annotation
feature/guopeng-quality
feature/daijiaheng-maintenance
feature/liuyang-tests
```

## 已完成

1. 将 MiCode Notes 原始源码导入 `master`，建立 `develop` 和 5 个成员分支。
2. 建立 Gradle 8.9 + AGP 8.7.3 构建基线，修复 Notification API 兼容问题。
3. 新增便签 AI 摘要（DeepSeek Chat Completions），标题栏左侧 AI 按钮可点击。
4. 新增复制便签正文（系统 ClipboardManager）。
5. 完成核心类注释、总体架构图、用例图、类图、维护变化图。
6. 执行 Android Lint，整理 183 个问题并完成质量分析报告。
7. 完成泛读、标注和维护报告，以及 11 页成果汇报 PPT、团队自评表。
8. 在 Android 34 x86_64 模拟器上验证：启动、新建/编辑便签、菜单、复制便签、AI 摘要真实网络返回。
9. 单元测试 2 个通过，`assembleDebug` 构建成功。
10. 新增 AI 摘要结果操作：复制摘要、插入正文、保存为新便签。
11. 新增便签置顶、收藏和更新时间/创建时间/标题排序。
12. 新增回收站入口、恢复便签和彻底删除；普通删除改为移入回收站。
13. 编辑页新增字数统计和预计阅读时间。

## 未完成 / 仍需注意

1. 郭鹏的 GitHub collaborator 邀请仍处于 pending，需要他接受。
2. 成员分支的 PR 目前是贡献记录，功能代码主要由当前实现完成，组员仍需按实际工作复核和补充。
3. 没有做 Android instrumentation / Espresso 自动化 UI 测试；只有 JVM prompt 单测 + 模拟器人工验证。
4. Lint 仍有 P0/P1 问题：Apache HttpClient 重复类、targetSdk 28 偏低、StaticFieldLeak、RTL/无障碍等。
5. 没有在真机和多种 Android 版本上测试，只在 Android 34 模拟器上验证。
6. AI 功能需要在构建时提供 `DEEPSEEK_API_KEY` 环境变量；仓库和本包都没有写入 Key。
7. 课程答辩前还需要组员按模板复核报告、PPT 和自评表内容。

## 构建

```powershell
cd 03_源代码
.\gradlew.bat assembleDebug
```

AI 摘要需要在构建环境设置：

```powershell
$env:DEEPSEEK_API_KEY = "你的 Key"
.\gradlew.bat assembleDebug
```

未设置 Key 时，应用可以构建和运行，点击 AI 按钮会提示未配置。
