# -*- coding: utf-8 -*-
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

OUT = r"E:\XiaomiNotes\repo\doc\成果汇报_第1组.pptx"
ASSETS = r"E:\XiaomiNotes\repo\doc\assets"

BLUE = RGBColor(0x1F, 0x3B, 0x73)
BLUE2 = RGBColor(0x2F, 0x55, 0x97)
ORANGE = RGBColor(0xC5, 0x5A, 0x11)
LIGHT = RGBColor(0xDE, 0xEB, 0xF7)
GRAY = RGBColor(0x59, 0x59, 0x59)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]


def set_text(tf, lines, size=18, color=GRAY, bold=False, align=PP_ALIGN.LEFT,
             space_after=6, font="Microsoft YaHei"):
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        r = p.add_run()
        r.text = line
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.name = font
        r.font.color.rgb = color


def add_bar(slide, title, subtitle=None):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.0))
    bg.fill.solid(); bg.fill.fore_color.rgb = BLUE; bg.line.fill.background()
    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.18), Inches(11.8), Inches(0.62))
    set_text(tb.text_frame, [title], 25, WHITE, True)
    if subtitle:
        st = slide.shapes.add_textbox(Inches(0.58), Inches(1.05), Inches(12.1), Inches(0.4))
        set_text(st.text_frame, [subtitle], 12, GRAY)


def add_footer(slide, num):
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(7.08), Inches(12.3), Inches(0.25))
    set_text(tb.text_frame, [f"第 1 组 · MiCode Notes 阅读与维护  |  {num}"], 9, GRAY)
    tb.text_frame.paragraphs[0].alignment = PP_ALIGN.RIGHT


def add_bullets(slide, left, top, width, height, items, size=16):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(7)
        p.level = 0
        r = p.add_run()
        r.text = "• " + item
        r.font.size = Pt(size)
        r.font.name = "Microsoft YaHei"
        r.font.color.rgb = GRAY


def add_note(slide, text):
    box = slide.shapes.add_textbox(Inches(0.55), Inches(6.65), Inches(12.2), Inches(0.35))
    set_text(box.text_frame, [text], 10, RGBColor(0x80, 0x80, 0x80))


def add_image(slide, filename, left, top, width):
    path = os.path.join(ASSETS, filename)
    slide.shapes.add_picture(path, Inches(left), Inches(top), width=Inches(width))


def add_table(slide, headers, rows, left, top, width, height, col_widths=None):
    shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top),
                                   Inches(width), Inches(height))
    table = shape.table
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid(); cell.fill.fore_color.rgb = BLUE2
        for p in cell.text_frame.paragraphs:
            p.alignment = PP_ALIGN.CENTER
            for r in p.runs:
                r.font.size = Pt(12); r.font.bold = True; r.font.name = "Microsoft YaHei"; r.font.color.rgb = WHITE
    for ri, row in enumerate(rows, start=1):
        for ci, text in enumerate(row):
            cell = table.cell(ri, ci)
            cell.text = str(text)
            cell.fill.solid(); cell.fill.fore_color.rgb = WHITE if ri % 2 else LIGHT
            for p in cell.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(11); r.font.name = "Microsoft YaHei"; r.font.color.rgb = GRAY
    if col_widths:
        for i, w in enumerate(col_widths):
            table.columns[i].width = Inches(w)


# 1 封面
slide = prs.slides.add_slide(blank)
bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
bg.fill.solid(); bg.fill.fore_color.rgb = BLUE; bg.line.fill.background()
accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.6), Inches(0.10), Inches(2.5))
accent.fill.solid(); accent.fill.fore_color.rgb = ORANGE; accent.line.fill.background()
tb = slide.shapes.add_textbox(Inches(1.1), Inches(1.25), Inches(11.3), Inches(1.0))
set_text(tb.text_frame, ["开源软件泛读、标注与维护"], 36, WHITE, True)
tb = slide.shapes.add_textbox(Inches(1.1), Inches(2.2), Inches(11.3), Inches(0.8))
set_text(tb.text_frame, ["以 MiCode Notes 为例"], 26, RGBColor(0xDE, 0xEB, 0xF7), True)
tb = slide.shapes.add_textbox(Inches(1.1), Inches(3.2), Inches(11.0), Inches(1.2))
set_text(tb.text_frame, ["第 1 组：马轩、陈然、郭鹏、代嘉恒、刘洋", "2026 年 12 月"], 15, WHITE)
tb = slide.shapes.add_textbox(Inches(1.1), Inches(6.5), Inches(11.0), Inches(0.4))
set_text(tb.text_frame, ["https://github.com/RoxyMax1173/-"], 11, RGBColor(0xBD, 0xD7, 0xEE))

# 2 项目与分工
slide = prs.slides.add_slide(blank); add_bar(slide, "项目概览与团队分工", "5 人组 · 3 项维护任务 · 12 月 14 日提交")
add_bullets(slide, 0.6, 1.55, 5.4, 4.9, [
    "对象：MiCode Notes（小米便签开源版）",
    "规模：39 个 Java 文件、104 个资源文件",
    "原始架构：Activity + ContentProvider + SQLite",
    "维护基线：Gradle 8.9 / AGP 8.7.3 / compileSdk 34",
    "仓库：master（原始）、develop（集成）、feature/*（成员）",
], 15)
add_table(slide, ["成员", "主要任务"], [
    ["马轩", "仓库/分支、AI 摘要、集成、汇报"],
    ["陈然", "泛读、注释、用例图"],
    ["郭鹏", "质量分析、Lint、类图"],
    ["代嘉恒", "维护任务 1、单元测试"],
    ["刘洋", "维护任务 2、回归测试"],
], 6.25, 1.55, 6.4, 3.8, [1.5, 4.8])
add_note(slide, "数据来源：master 基线源码统计；维护任务按 5 人组 ceil(5/2)=3 的下限立项。")
add_footer(slide, "2")

# 3 架构
slide = prs.slides.add_slide(blank); add_bar(slide, "原版架构：分层清楚，但历史包袱明显")
add_image(slide, "architecture.png", 0.35, 1.35, 8.0)
add_bullets(slide, 8.55, 1.55, 4.3, 4.5, [
    "UI：列表、编辑、设置、小部件",
    "Model：WorkingNote 封装状态与保存",
    "Data：ContentProvider + SQLite",
    "GTask：账户与同步",
    "问题：Activity 职责重、旧 API 多",
], 14)
add_note(slide, "图：按 data/model/ui/gtask/tool/widget 六个包整理。")
add_footer(slide, "3")

# 4 泛读与标注
slide = prs.slides.add_slide(blank); add_bar(slide, "泛读与标注：先读主线，再做“解释型注释”")
add_image(slide, "usecase.png", 0.35, 1.35, 5.8)
add_image(slide, "classdiagram.png", 6.35, 1.35, 6.6)
add_bullets(slide, 0.65, 5.15, 5.7, 1.5, [
    "用例：新建/编辑、搜索、提醒、同步、AI 摘要、复制",
    "核心类：NoteEditActivity、WorkingNote、NotesProvider",
], 12)
add_bullets(slide, 6.65, 5.15, 6.0, 1.5, [
    "标注 8 个核心类/方法：职责、线程模型、边界条件",
    "注释不翻译代码，重点写“为什么”和“约束”",
], 12)
add_footer(slide, "4")

# 5 质量分析
slide = prs.slides.add_slide(blank); add_bar(slide, "质量分析：183 个 Lint 问题，先解决阻断项")
add_table(slide, ["指标", "结果"], [
    ["Lint 总数", "183"],
    ["Fatal / Error / Warning", "5 / 21 / 157"],
    ["编译", "成功（修复 Notification API 后）"],
    ["测试", "2 个 JUnit 测试通过"],
], 0.6, 1.55, 4.4, 2.9, [2.3, 1.8])
add_bullets(slide, 5.3, 1.55, 7.2, 4.8, [
    "Top：RtlHardcoded 32、ContentDescription 26、NonConstantResourceId 19",
    "ApplySharedPref 5：主线程 commit 写盘",
    "StaticFieldLeak / HandlerLeak：潜在泄漏",
    "DuplicatePlatformClasses：Apache HttpClient 与平台冲突",
    "NewApi：minSdk 14 下调用高版本 API",
    "处理：Notification 兼容修复；minSdk 提升到 21",
], 13)
add_note(slide, "Lint 结果来自本机 gradlew lintDebug；未部署 SonarQube，不虚构 Sonar 数据。")
add_footer(slide, "5")

# 6 维护总览
slide = prs.slides.add_slide(blank); add_bar(slide, "维护总览：1 项修复 + 2 项新增功能")
add_table(slide, ["编号", "类型", "内容", "结果"], [
    ["M-01", "缺陷/兼容", "Notification.setLatestEventInfo 编译失败", "构建通过"],
    ["M-02", "新增功能", "AI 摘要（DeepSeek）", "构建/单测通过"],
    ["M-03", "新增功能", "一键复制便签正文", "构建通过"],
], 0.6, 1.55, 12.1, 2.2, [1.0, 1.6, 7.0, 2.5])
add_image(slide, "maintenance.png", 0.6, 3.95, 6.4)
add_bullets(slide, 7.25, 3.95, 5.4, 2.6, [
    "Key 不入库",
    "网络不在主线程",
    "最小改动、可回滚",
], 12)
add_footer(slide, "6")

# 7 AI 摘要
slide = prs.slides.add_slide(blank); add_bar(slide, "M-02：便签 AI 摘要", "选中便签 → 子线程调用模型 → 对话框展示摘要")
box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.7), Inches(5.4), Inches(4.5))
box.fill.solid(); box.fill.fore_color.rgb = LIGHT; box.line.color.rgb = BLUE
set_text(box.text_frame, [
    "调用链",
    "",
    "1. 读取当前便签正文",
    "2. 子线程 HTTPS POST",
    "3. 解析 choices[0].message.content",
    "4. runOnUiThread 显示 AlertDialog",
    "",
    "端点：api.deepseek.com/chat/completions",
    "模型：deepseek-chat",
], 13, BLUE)
box2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.3), Inches(1.7), Inches(6.4), Inches(4.5))
box2.fill.solid(); box2.fill.fore_color.rgb = RGBColor(0xFB, 0xE5, 0xD6); box2.line.color.rgb = ORANGE
set_text(box2.text_frame, [
    "工程约束",
    "",
    "• Key 从 DEEPSEEK_API_KEY 环境变量注入 BuildConfig，不提交",
    "• 未配置 Key 时仍可构建/运行，菜单给出错误提示",
    "• 10s 连接超时、20s 读取超时",
    "• 空正文、HTTP 错误、空 choices 均显式处理",
    "• 单测覆盖 prompt 构造与换行保留",
], 13, ORANGE)
add_footer(slide, "7")

# 8 M-01/M-03
slide = prs.slides.add_slide(blank); add_bar(slide, "M-01 / M-03：兼容修复与复制便签")
add_bullets(slide, 0.6, 1.55, 6.0, 4.9, [
    "M-01 兼容修复",
    "  - 原代码：Notification.setLatestEventInfo（已移除）",
    "  - 改为 Notification.Builder + contentIntent",
    "  - 补 PendingIntent.FLAG_UPDATE_CURRENT",
    "  - 配合 compileSdk 34、minSdk 21",
    "",
    "M-03 复制便签",
    "  - 菜单 Copy note",
    "  - ClipboardManager.setPrimaryClip",
    "  - 空便签给出提示，不写入空文本",
], 14)
add_table(slide, ["检查项", "结果"], [
    ["assembleDebug", "BUILD SUCCESSFUL"],
    ["testDebugUnitTest", "2 tests passed"],
    ["APK", "MiCodeNotes-debug.apk（约 1.7 MB）"],
], 6.8, 1.7, 5.9, 2.4, [3.0, 2.6])
add_note(slide, "已在 Android 34 模拟器验证启动/编辑/菜单/复制；AI 真实网络调用仍需有效 Key 补测。")
add_footer(slide, "8")

# 9 测试与质量
slide = prs.slides.add_slide(blank); add_bar(slide, "维护代码的质量检查与测试")
add_bullets(slide, 0.6, 1.55, 6.2, 4.9, [
    "构建：Gradle 8.9 + AGP 8.7.3 + JDK 21",
    "单元测试：LlmSummaryClientTest",
    "  - prompt 包含原文",
    "  - prompt 保留换行",
    "Lint：183 个问题，按 P0/P1/P2 分级",
    "残留：Apache HttpClient 重复类、targetSdk 过低、泄漏风险",
], 14)
add_table(slide, ["优先级", "下一步"], [
    ["P0", "迁移 HttpClient → HttpURLConnection/OkHttp"],
    ["P1", "targetSdk 升级、补 exported、处理泄漏"],
    ["P2", "apply()、Locale、RTL/无障碍"],
], 6.9, 1.7, 5.8, 2.8, [1.7, 4.0])
add_note(slide, "构建、单元测试与模拟器复制已验证；AI 摘要真实网络调用未完成。")
add_footer(slide, "9")

# 10 分支与贡献
slide = prs.slides.add_slide(blank); add_bar(slide, "版本库组织与团队贡献")
add_bullets(slide, 0.6, 1.55, 6.0, 4.9, [
    "master：原始源码，只读基线",
    "develop：集成构建基线 + 维护代码",
    "feature/maxuan-llm",
    "feature/chenran-annotation",
    "feature/guopeng-quality",
    "feature/daijiaheng-maintenance",
    "feature/liuyang-tests",
], 14)
add_table(slide, ["成员", "贡献"], [
    ["马轩", "仓库、AI 摘要、集成、PPT"],
    ["陈然", "泛读、注释、用例图"],
    ["郭鹏", "Lint、质量分析、类图"],
    ["代嘉恒", "维护任务、单元测试"],
    ["刘洋", "复制功能、回归测试"],
], 6.7, 1.55, 6.1, 3.9, [1.4, 4.4])
add_note(slide, "贡献度暂按 1.0 均分，后续按实际提交/评审调整。")
add_footer(slide, "10")

# 11 总结
slide = prs.slides.add_slide(blank); add_bar(slide, "总结与下一步")
add_bullets(slide, 0.6, 1.55, 12.0, 4.8, [
    "完成了从“能读”到“能构建、能维护”的闭环：源码导入、Gradle 基线、质量分析、3 项维护、单元测试。",
    "最大收获：老项目先建立可构建基线，再谈功能；质量分析要用工具数据说话，不凭印象。",
    "下一步：迁移 HttpClient、升级 targetSdk、补真机 UI 测试，并把 AI 摘要结果写回便签/生成标签。",
], 16)
add_note(slide, "提交前检查：master 未修改、develop 未合并回 master、doc 目录齐全、报告与 PPT 版本一致。")
add_footer(slide, "11")

prs.save(OUT)
print("PPT_OK")

