# MiCode Notes 阅读、标注与维护

本仓库基于 [MiCode/Notes](https://github.com/MiCode/Notes) 的 Android 便签源码，完成课程中的开源软件泛读、标注、质量分析与维护实践。

## 目录

```text
src/           Android 源码（原始 Eclipse 目录结构）
res/           资源文件
doc/           报告、自评表、汇报 PPT 与图表
build.gradle   Gradle 构建配置（develop 分支）
```

## 分支

```text
master     原始小米便签源码基线，只读
develop    小组集成分支
feature/*  成员任务分支
```

## 构建

环境：

```text
JDK 21
Android SDK Platform 34
Gradle 8.9
Android Gradle Plugin 8.7.3
```

构建：

```powershell
.\gradlew.bat assembleDebug
```

APK 输出：

```text
build/outputs/apk/debug/MiCodeNotes-debug.apk
```

## AI 摘要配置

AI 摘要通过环境变量读取 DeepSeek API Key，不把 Key 提交到仓库：

```powershell
$env:DEEPSEEK_API_KEY = "your-key"
.\gradlew.bat assembleDebug
```

未配置 Key 时，应用可以正常构建和运行，点击 AI summary 会提示未配置。
