# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

OUT_DIR = r"E:\XiaomiNotes\repo\doc"
ASSETS = os.path.join(OUT_DIR, "assets")
os.makedirs(OUT_DIR, exist_ok=True)


def set_run(run, size=12, bold=False, color=None, name="宋体"):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = RGBColor(*color)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = rPr.makeelement(qn("w:rFonts"), {})
        rPr.append(rFonts)
    rFonts.set(qn("w:eastAsia"), name)


def new_doc(title, subtitle):
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.4)
    sec.right_margin = Cm(2.2)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run(p.add_run(title), 22, True, (0x1F, 0x3B, 0x73), "黑体")
    p.paragraph_format.space_after = Pt(6)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run(p.add_run(subtitle), 12, False, (0x59, 0x59, 0x59), "宋体")
    p.paragraph_format.space_after = Pt(18)
    return doc


def h(doc, text, level=1):
    p = doc.add_heading(level=level)
    r = p.add_run(text)
    set_run(r, {1: 16, 2: 14, 3: 12}.get(level, 12), True,
            (0x1F, 0x3B, 0x73) if level == 1 else (0x2F, 0x55, 0x97), "黑体")
    p.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    p.paragraph_format.space_after = Pt(5)
    return p


def p(doc, text, bold=False, size=12, indent=True, color=None, name="宋体"):
    para = doc.add_paragraph()
    para.paragraph_format.line_spacing = 1.35
    para.paragraph_format.space_after = Pt(4)
    if indent:
        para.paragraph_format.first_line_indent = Cm(0.74)
    set_run(para.add_run(text), size, bold, color, name)
    return para


def bullet(doc, text, size=11.5):
    para = doc.add_paragraph(style="List Bullet")
    para.paragraph_format.line_spacing = 1.3
    para.paragraph_format.space_after = Pt(2)
    set_run(para.add_run(text), size, False, None, "宋体")


def code_block(doc, lines, size=9):
    for line in lines:
        para = doc.add_paragraph()
        para.paragraph_format.left_indent = Cm(0.6)
        para.paragraph_format.space_after = Pt(0)
        para.paragraph_format.line_spacing = 1.0
        r = para.add_run(line if line else " ")
        set_run(r, size, False, (0x40, 0x40, 0x40), "Consolas")


def table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, text in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        para = c.paragraphs[0]
        set_run(para.add_run(text), 10.5, True, (0x1F, 0x3B, 0x73), "宋体")
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for row in rows:
        cells = t.add_row().cells
        for i, text in enumerate(row):
            cells[i].text = ""
            para = cells[i].paragraphs[0]
            set_run(para.add_run(str(text)), 10.5, False, None, "宋体")
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def image(doc, filename, width=16.0, caption=None):
    path = os.path.join(ASSETS, filename)
    doc.add_picture(path, width=Cm(width))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    if caption:
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_run(para.add_run(caption), 9, False, (0x59, 0x59, 0x59), "宋体")
        para.paragraph_format.space_after = Pt(8)


# ============================================================
# 质量分析报告
# ============================================================
doc = new_doc("开源软件质量分析报告", "MiCode Notes（Android 便签）· 第 1 组")

p(doc, "撰写人员：马轩、陈然、郭鹏、代嘉恒、刘洋", bold=True, size=11, indent=False)
p(doc, "分析对象：MiCode/Notes 原始源码；分析分支：master；维护基线：develop。",
  size=10.5, indent=False, color=(0x59, 0x59, 0x59))

h(doc, "1 待分析代码概述")
p(doc, "MiCode Notes 是小米便签的社区开源版，采用 Android Java 编写，原始工程为 Eclipse/Ant 目录结构。"
       "本次分析基于 master 分支的原始代码，共 39 个 Java 源文件、104 个资源文件，包结构如下：")
bullet(doc, "data：Notes、NotesDatabaseHelper、NotesProvider、Contact，负责数据模型与 ContentProvider。")
bullet(doc, "model：Note、WorkingNote，封装单条便签的状态、保存与加载。")
bullet(doc, "ui：NotesListActivity、NoteEditActivity、NotesPreferenceActivity 及适配器、对话框。")
bullet(doc, "gtask：GTaskClient、GTaskManager、GTaskSyncService，负责 Google Tasks 同步。")
bullet(doc, "tool：DataUtils、BackupUtils、ResourceParser，提供数据、备份、资源工具。")
bullet(doc, "widget：桌面小部件 Provider。")
p(doc, "原始工程没有 Gradle 构建文件，且使用已移除的 Notification.setLatestEventInfo、Apache HttpClient 等旧 API。"
       "为完成质量分析，先在 develop 分支补充 Gradle 8.9 + AGP 8.7.3 构建配置，并做最小兼容性修复，"
       "使项目可以在 JDK 21、compileSdk 34 下构建。")

h(doc, "2 质量分析方法")
h(doc, "2.1 分析对象与要素", 2)
p(doc, "分析对象包括 Java 源码、AndroidManifest.xml、res 资源与 Gradle 配置。重点关注：")
bullet(doc, "编程规范：命名、注释、硬编码、Locale、SharedPreferences 使用。")
bullet(doc, "代码结构：包依赖、类职责、Activity 与数据层耦合、重复代码。")
bullet(doc, "编程技巧：异步任务、数据库游标、网络请求、生命周期、线程安全。")
bullet(doc, "缺陷与兼容性：已移除 API、minSdk 与 API 级别、依赖冲突、权限与导出组件。")

h(doc, "2.2 分析方法", 2)
p(doc, "采用“工具扫描 + 人工审查 + 构建验证”三种方式：")
bullet(doc, "工具扫描：Android Lint（gradlew lintDebug），并使用 javac 编译警告辅助定位。")
bullet(doc, "人工审查：按包阅读核心类，重点检查 Activity 生命周期、ContentProvider、数据库和同步模块。")
bullet(doc, "构建验证：用 Gradle 8.9/AGP 8.7.3 实际编译，区分“代码问题”和“构建环境问题”。")
p(doc, "本次环境没有部署 SonarQube，因此没有把 SonarQube 结果写入报告；Lint 结果全部来自本机实际运行。")

h(doc, "2.3 分析工具配置", 2)
table(doc, ["项目", "配置"], [
    ["JDK", "OpenJDK 21.0.10"],
    ["Android SDK", "Platform 34 / Build Tools 34.0.0"],
    ["Gradle / AGP", "Gradle 8.9 / AGP 8.7.3"],
    ["Lint", "gradlew lintDebug，HTML/XML/TXT 报告"],
    ["构建", "gradlew assembleDebug，实际生成 APK"],
], widths=[4, 11])

h(doc, "3 人工代码审查")
h(doc, "3.1 编程规范", 2)
p(doc, "原始代码整体命名清晰，包名与类名基本能表达职责，但存在以下规范问题：")
bullet(doc, "SharedPreferences 大量使用 commit()，共 5 处 Lint 警告，主线程同步写磁盘，建议改为 apply()。")
bullet(doc, "GTaskClient 中 toLowerCase() 未指定 Locale，存在土耳其语等 Locale 下的行为差异。")
bullet(doc, "部分布局硬编码尺寸、文本和方向，Lint 报告 RtlHardcoded 32 处、TypographyEllipsis 16 处。")
bullet(doc, "部分资源缺少 contentDescription，Lint 报告 ContentDescription 26 处，影响无障碍体验。")
bullet(doc, "部分注释是“代码翻译”，缺少对边界条件、线程模型和数据流约束的说明。")

h(doc, "3.2 代码结构", 2)
p(doc, "项目按 data/model/ui/gtask/tool/widget 分层，职责总体清楚。但存在以下结构问题：")
bullet(doc, "NoteEditActivity 职责过重：同时处理编辑、菜单、提醒、分享、快捷方式、AI 摘要等，方法数量多，后续维护容易继续膨胀。")
bullet(doc, "WorkingNote 同时承担状态容器、数据库读写和业务规则，边界不够单一。")
bullet(doc, "gtask 同步模块与 UI 通过 Service/Broadcast 耦合，错误处理分散，测试困难。")
bullet(doc, "多个 Activity 直接操作 ContentResolver，缺少统一 Repository 层，重复查询逻辑较多。")

h(doc, "3.3 编程技巧", 2)
p(doc, "项目使用 AsyncTask、Handler、SQLiteOpenHelper、ContentProvider 等传统 Android 技术，"
       "在当年合理，但在现代 Android 上存在明显局限：")
bullet(doc, "AsyncTask 已废弃，生命周期取消和异常传播不完善；AI 摘要新增代码改用 Thread + runOnUiThread，避免在主线程发起网络请求。")
bullet(doc, "数据库操作依赖 SQLiteOpenHelper，缺少事务边界和批量操作的统一封装。")
bullet(doc, "网络同步使用 Apache HttpClient，既带来依赖冲突，也不利于现代 TLS/连接池管理。")
bullet(doc, "部分回调直接持有 Activity 引用，Lint 报告 StaticFieldLeak 5 处，存在泄漏风险。")

h(doc, "3.4 代码缺陷", 2)
p(doc, "人工审查与构建验证发现以下真实缺陷或兼容性问题：")
table(doc, ["编号", "位置", "问题", "影响"], [
    ["D-01", "GTaskASyncTask.showNotification", "调用已移除的 Notification.setLatestEventInfo", "compileSdk 34 下编译失败；低版本行为也不一致"],
    ["D-02", "build.gradle 依赖", "Apache HttpClient 与 Android 平台类重名", "Lint DuplicatePlatformClasses 错误，存在运行时冲突风险"],
    ["D-03", "AndroidManifest / targetSdk", "targetSdk 过低，组件导出属性不完整", "Android 12+ 安装/启动兼容性风险"],
    ["D-04", "SharedPreferences", "commit() 在主线程同步写", "编辑页/设置页可能出现卡顿"],
    ["D-05", "GTaskClient", "toLowerCase() 未指定 Locale", "特定语言环境下邮箱判断错误"],
    ["D-06", "布局与资源", "硬编码方向、缺少 contentDescription", "RTL/无障碍体验差"],
], widths=[1.3, 4.2, 7.0, 4.0])

h(doc, "4 工具分析")
p(doc, "执行 gradlew lintDebug 后，Lint 共报告 183 个问题：Fatal 5、Error 21、Warning 157。"
       "数量最多的类型如下（同一问题可能在多个文件重复出现）：")
table(doc, ["Lint 类型", "数量", "说明"], [
    ["RtlHardcoded", "32", "布局中使用 left/right 等硬编码方向"],
    ["ContentDescription", "26", "图片/控件缺少无障碍描述"],
    ["NonConstantResourceId", "19", "switch 使用 R.id，建议改为 if/else 或 view binding"],
    ["TypographyEllipsis", "16", "使用 ... 而不是 …"],
    ["MissingTranslation", "12", "多语言资源缺失"],
    ["UnusedResources", "9", "未使用资源"],
    ["ApplySharedPref", "5", "建议 apply() 替代 commit()"],
    ["StaticFieldLeak", "5", "静态字段持有 Context/View 风险"],
    ["DuplicatePlatformClasses", "4", "Apache HttpClient 与平台类冲突"],
    ["NewApi", "3", "minSdk 14 下调用高版本 API"],
], widths=[6.0, 2.2, 7.0])
p(doc, "其中与构建直接相关的问题已经处理：")
bullet(doc, "D-01：用 Notification.Builder + setContentTitle/setContentText/setContentIntent 替代 setLatestEventInfo。")
bullet(doc, "D-03：将 minSdk 提升到 21，targetSdk 暂保持 28，先保证可构建、可安装。")
bullet(doc, "D-02：为通过编译暂时引入 httpclient 4.5.14，并在 packaging 中排除 META-INF 冲突文件；这是“可构建”的权宜方案，后续应迁移到 HttpURLConnection/OkHttp。")
p(doc, "未处理的问题按优先级排序：")
table(doc, ["优先级", "问题", "建议"], [
    ["P0", "DuplicatePlatformClasses / Apache HttpClient", "迁移到 HttpURLConnection 或 OkHttp，移除 httpclient 依赖"],
    ["P1", "StaticFieldLeak、HandlerLeak", "改为 WeakReference 或生命周期感知组件"],
    ["P1", "targetSdk 过低、组件导出", "升级 targetSdk，补 android:exported"],
    ["P2", "ApplySharedPref、DefaultLocale", "apply()、Locale.ROOT/getDefault()"],
    ["P2", "RtlHardcoded、ContentDescription", "使用 start/end，补 contentDescription"],
], widths=[2.0, 6.0, 7.0])

h(doc, "5 结论")
p(doc, "MiCode Notes 的代码结构清晰、功能完整，是学习 Android 传统架构的合适样本；但项目年代较早，"
       "存在已移除 API、依赖冲突、targetSdk 过低、主线程写盘、无障碍与 RTL 支持不足等质量问题。"
       "本次分析先解决了阻断构建的 Notification API 问题，并用 Gradle 建立了可复现的构建基线；"
       "其余问题已按 P0/P1/P2 排序，作为后续维护和测试的输入。")

doc.save(os.path.join(OUT_DIR, "开源软件质量分析报告_第1组.docx"))

# ============================================================
# 泛读、标注和维护报告
# ============================================================
doc = new_doc("开源软件泛读、标注和维护报告", "MiCode Notes（Android 便签）· 第 1 组")

p(doc, "撰写人员：马轩、陈然、郭鹏、代嘉恒、刘洋", bold=True, size=11, indent=False)
p(doc, "仓库：https://github.com/RoxyMax1173/-　　分支：master（基线）/ develop（集成）",
  size=10.5, indent=False, color=(0x59, 0x59, 0x59))

h(doc, "1 开源软件的代码泛读")
h(doc, "1.1 开源软件的功能与整体架构", 2)
p(doc, "MiCode Notes 是小米便签的社区开源版，核心功能包括：便签列表、新建/编辑便签、文件夹、搜索、提醒、"
       "桌面小部件、备份与 Google Tasks 同步。应用采用单 Activity + ContentProvider 的传统 Android 架构，"
       "数据保存在 SQLite，UI 通过 Adapter 展示列表。")
image(doc, "architecture.png", 16.2, "图 1  MiCode Notes 总体架构（按包职责整理）")
p(doc, "从图 1 可见，UI 层不直接访问 SQLite，而是通过 model 层的 WorkingNote 和 data 层的 NotesProvider 完成读写；"
       "gtask 模块独立负责账户与同步；tool 包提供数据、备份、资源解析等横切能力。")

h(doc, "1.2 开源软件的包结构与类关系", 2)
p(doc, "项目共 6 个包：data、model、ui、gtask、tool、widget。核心类关系如图 2、图 3 所示。")
image(doc, "usecase.png", 15.5, "图 2  便签应用用例图（含本次新增 AI 摘要、复制便签）")
image(doc, "classdiagram.png", 16.2, "图 3  核心类关系（简化类图）")
p(doc, "NoteEditActivity 负责编辑页交互，WorkingNote 封装当前便签的状态与保存，Note 保存字段，"
       "NotesProvider 和 NotesDatabaseHelper 负责 ContentProvider 与 SQLite 持久化。"
       "该结构的优点是层次清楚、数据访问统一；缺点是 Activity 与 model 层仍存在较多直接耦合，"
       "WorkingNote 职责偏重，单元测试困难。")

h(doc, "1.3 功能与模块对应关系", 2)
table(doc, ["功能", "主要类/文件", "说明"], [
    ["便签列表", "NotesListActivity、NotesListAdapter、NotesListItem", "列表、文件夹、下拉菜单"],
    ["新建/编辑", "NoteEditActivity、NoteEditText、WorkingNote", "文本编辑、字体、清单模式"],
    ["数据持久化", "NotesProvider、NotesDatabaseHelper、Note", "ContentProvider + SQLite"],
    ["提醒", "AlarmReceiver、AlarmAlertActivity、DateTimePickerDialog", "AlarmManager 提醒"],
    ["同步", "GTaskClient、GTaskManager、GTaskSyncService", "Google Tasks 同步"],
    ["备份/工具", "BackupUtils、DataUtils、ResourceParser", "备份、删除、资源映射"],
    ["桌面小部件", "NoteWidgetProvider_2x/4x", "AppWidget"],
    ["AI 摘要（新增）", "LlmSummaryClient、NoteEditActivity", "DeepSeek Chat Completions"],
    ["复制便签（新增）", "NoteEditActivity", "系统剪贴板"],
], widths=[3.8, 7.4, 5.0])

h(doc, "2 源代码的代码标注")
p(doc, "本轮采用“核心类优先”的标注方式，在源码中补充类级/方法级注释，重点说明职责、输入输出、"
       "线程模型和边界条件；没有做逐行翻译式注释。已标注的核心位置如下：")
table(doc, ["文件/类", "标注内容", "类型"], [
    ["model/WorkingNote.java", "便签状态容器与保存/加载职责", "类级"],
    ["model/Note.java", "便签字段与 ContentValues 映射", "类级"],
    ["data/NotesProvider.java", "UriMatcher 与 CRUD 分发", "类级"],
    ["data/NotesDatabaseHelper.java", "数据库版本与建表", "类级"],
    ["tool/DataUtils.java", "批量删除、查询工具", "类级"],
    ["ui/NoteEditActivity.java", "AI 摘要、复制便签的交互与异步回调", "方法级"],
    ["tool/LlmSummaryClient.java", "DeepSeek 请求、JSON 解析、错误处理", "类级/方法级"],
    ["gtask/remote/GTaskASyncTask.java", "通知构建与 API 兼容修复", "方法级"],
], widths=[6.2, 7.0, 3.0])
p(doc, "标注原则：注释解释“为什么”和“约束”，例如网络请求不能在主线程、Key 不能写入源码、"
       "通知 API 在 compileSdk 34 下必须替换；简单的 getter/setter 不重复注释。")

h(doc, "3 源代码的维护")
h(doc, "3.1 维护任务列表", 2)
p(doc, "5 人组按“至少 3 项，且不少于组员人数一半（向上取整）”的要求，立项 3 项维护任务；"
       "其中 1 项为缺陷/兼容性修复，2 项为新增功能。")
table(doc, ["编号", "类型", "任务", "主要文件", "状态"], [
    ["M-01", "缺陷修复", "修复 Notification.setLatestEventInfo 在 compileSdk 34 下编译失败", "GTaskASyncTask.java", "已完成，构建通过"],
    ["M-02", "新增功能", "便签 AI 摘要（DeepSeek）", "LlmSummaryClient.java、NoteEditActivity.java、menu/strings", "已完成，构建/单测通过"],
    ["M-03", "新增功能", "一键复制便签正文", "NoteEditActivity.java、menu/strings", "已完成，构建通过"],
], widths=[1.3, 2.2, 6.8, 5.0, 3.5])
p(doc, "说明：M-01 同时包含 Gradle 构建基线（Gradle 8.9、AGP 8.7.3、compileSdk 34、minSdk 21），"
       "否则原工程无法在现代 Android Studio 中构建；该基线只放在 develop，不修改 master 的原始源码。")

h(doc, "3.2 维护后源代码的结构", 2)
p(doc, "维护后新增/修改的关系如图 4 所示。NoteEditActivity 新增两个菜单入口；AI 摘要通过 LlmSummaryClient "
       "走 HTTPS 调用 DeepSeek；复制便签直接使用系统 ClipboardManager；GTaskASyncTask 的通知构建改为 Notification.Builder。")
image(doc, "maintenance.png", 16.2, "图 4  维护后的关键变化")

h(doc, "3.3 维护代码的质量检查与单元测试", 2)
p(doc, "维护代码执行了以下检查：")
table(doc, ["检查项", "命令/方式", "结果"], [
    ["编译", "gradlew assembleDebug", "BUILD SUCCESSFUL，生成 MiCodeNotes-debug.apk"],
    ["单元测试", "gradlew testDebugUnitTest", "2 个测试通过（LlmSummaryClientTest）"],
    ["Lint", "gradlew lintDebug", "183 个问题；维护相关 NewApi 已通过 minSdk 21 处理，DuplicatePlatformClasses 仍保留并记录"],
    ["代码审查", "交叉阅读 + diff", "AI 请求不在主线程；Key 不进入仓库；复制功能无网络依赖"],
    ["模拟器", "Android 34 x86_64 AVD", "安装启动、编辑、菜单、复制便签、AI 摘要已人工验证"],
], widths=[3.0, 6.0, 7.0])
p(doc, "单元测试覆盖点：")
bullet(doc, "buildPrompt 保留原始便签文本，不丢失用户内容。")
bullet(doc, "buildPrompt 保留换行，避免多行便签被压成一行。")
p(doc, "UI 验证：已在 Android 34 x86_64 模拟器（NotesTest）安装并启动应用，进入编辑页输入测试便签，"
       "通过菜单执行 Copy note，系统键盘的剪贴板建议显示便签正文；"
       "随后点击标题栏左侧的 AI 按钮，输入 “I have an apple.”，模型返回中文摘要 “我有一个苹果。”，"
       "对话框显示正常，说明真实网络调用、JSON 解析和 UI 回调均已打通。")
image(doc, "device_copy.png", 7.2, "图 5  模拟器中的编辑页与复制后的剪贴板建议（脱敏测试文本）")
image(doc, "device_ai_left.png", 7.2, "图 6  点击标题栏左侧 AI 按钮后返回中文摘要")

h(doc, "3.4 维护后的实现原则", 2)
p(doc, "AI 摘要的调用链如下：")
code_block(doc, [
    "NoteEditActivity.requestAiSummary()",
    "  -> 读取 mWorkingNote.getContent()",
    "  -> new Thread: LlmSummaryClient.summarize(content)",
    "  -> HTTPS POST https://api.deepseek.com/chat/completions",
    "  -> 解析 choices[0].message.content",
    "  -> runOnUiThread: AlertDialog 展示摘要",
])
p(doc, "实现原则：")
bullet(doc, "网络请求在子线程执行，结果通过 runOnUiThread 回到 UI 线程。")
bullet(doc, "API Key 通过环境变量 DEEPSEEK_API_KEY 注入 BuildConfig，不提交到 Git。")
bullet(doc, "未配置 Key 时应用仍可构建运行，点击菜单给出错误提示。")
bullet(doc, "复制便签只依赖系统 ClipboardManager，不引入第三方库。")
bullet(doc, "原始 master 分支保持只读；维护代码在 develop 集成，成员分支合并后再进入 develop。")

h(doc, "4 实践收获")
p(doc, "通过本次泛读和维护，我理解了传统 Android 应用的 ContentProvider + SQLite + Activity 架构，"
       "也看到了老项目在现代构建链下的典型问题：已移除 API、依赖冲突、targetSdk 过低、主线程 I/O 和无障碍缺失。")
p(doc, "维护过程中最大的收获是：不要一上来改业务逻辑，先把“可构建、可验证”的基线建立起来；"
       "否则无法判断问题来自代码还是环境。其次，新增 AI 功能时要把网络调用、Key 管理和 UI 回调分开，"
       "否则很容易在主线程发起网络请求或把密钥写进仓库。")

h(doc, "5 大模型 CASE 的使用")
h(doc, "5.1 使用的大模型 CASE 功能", 2)
p(doc, "本次使用 DeepSeek Chat Completions 作为 CASE：输入便签正文，要求模型用一句中文总结核心内容，"
       "只输出摘要。模型调用参数为 model=deepseek-chat、temperature=0.3、max_tokens=120。")
h(doc, "5.2 大模型辅助实现的代码", 2)
p(doc, "LlmSummaryClient 负责构造 messages、发送 HTTPS POST、解析 JSON 和错误处理；"
       "NoteEditActivity 负责菜单入口、子线程调用和结果对话框。核心代码如下：")
code_block(doc, [
    "JSONObject message = new JSONObject();",
    "message.put(\"role\", \"user\");",
    "message.put(\"content\", \"请用一句中文总结下面便签的核心内容，只输出摘要：\\n\" + text);",
    "payload.put(\"model\", \"deepseek-chat\");",
    "payload.put(\"messages\", messages);",
    "payload.put(\"temperature\", 0.3);",
    "payload.put(\"max_tokens\", 120);",
    "connection.setRequestProperty(\"Authorization\", \"Bearer \" + key);",
])
h(doc, "5.3 大模型辅助实现的收获", 2)
p(doc, "大模型适合承担“把需求转成可运行骨架”的工作，例如生成 HTTP 请求、JSON 解析、异常分支和菜单注册；"
       "但 Key 管理、线程切换、错误提示和边界条件仍必须人工审查。"
       "本次没有把模型生成的代码直接合并，而是逐段检查了请求方法、超时、空内容、HTTP 错误和 JSON 空结果。"
       "后续可以把摘要结果写入便签字段，或增加“生成标签/待办”功能，但需要数据库迁移和更多测试。")

doc.save(os.path.join(OUT_DIR, "开源软件泛读标注和维护报告_第1组.docx"))
print("DOCS_OK")
