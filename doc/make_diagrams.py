# -*- coding: utf-8 -*-
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse, Circle
import matplotlib.font_manager as fm

FONT = "Microsoft YaHei"
plt.rcParams["font.family"] = FONT
plt.rcParams["axes.unicode_minus"] = False

OUT = r"E:\XiaomiNotes\repo\doc\assets"
os.makedirs(OUT, exist_ok=True)

BLUE = "#2F5597"
LIGHT = "#DEEBF7"
ORANGE = "#C55A11"
ORANGE_LIGHT = "#FBE5D6"
GRAY = "#595959"


def box(ax, x, y, w, h, title, lines=None, color=LIGHT, edge=BLUE, title_color=BLUE):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.015,rounding_size=0.02",
                       linewidth=1.4, edgecolor=edge, facecolor=color)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h - 0.06, title, ha="center", va="top",
            fontsize=12, color=title_color, fontweight="bold")
    if lines:
        ax.text(x + w / 2, y + h - 0.28, "\n".join(lines), ha="center", va="top",
                fontsize=9, color="#333333", linespacing=1.45)


def arrow(ax, x1, y1, x2, y2, color=GRAY, style="-|>", lw=1.3, ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style,
                                 mutation_scale=13, linewidth=lw, color=color,
                                 linestyle=ls, shrinkA=2, shrinkB=2))


# 1. 总体架构图
fig, ax = plt.subplots(figsize=(12, 6.8))
ax.set_xlim(0, 12); ax.set_ylim(0, 7); ax.axis("off")
ax.text(6, 6.72, "MiCode Notes 总体架构", ha="center", va="top", fontsize=18, fontweight="bold", color=BLUE)
# UI
box(ax, 0.4, 4.9, 3.3, 1.15, "UI 层", ["NotesListActivity", "NoteEditActivity", "Preference / Widget"])
box(ax, 4.2, 4.9, 3.3, 1.15, "模型层", ["WorkingNote", "Note", "NoteItemData"])
box(ax, 8.0, 4.9, 3.3, 1.15, "数据层", ["NotesProvider", "NotesDatabaseHelper", "SQLite"])
# lower
box(ax, 0.4, 2.7, 3.3, 1.3, "同步与账户", ["GTaskManager", "GTaskClient", "GTaskSyncService"], color="#FFF2CC", edge="#BF9000", title_color="#7F6000")
box(ax, 4.2, 2.7, 3.3, 1.3, "工具与解析", ["DataUtils", "BackupUtils", "ResourceParser"], color="#E2F0D9", edge="#548235", title_color="#375623")
box(ax, 8.0, 2.7, 3.3, 1.3, "维护新增", ["LlmSummaryClient", "AI 摘要菜单", "复制便签"], color=ORANGE_LIGHT, edge=ORANGE, title_color=ORANGE)
# arrows
arrow(ax, 2.05, 4.9, 2.05, 4.0)
arrow(ax, 5.85, 4.9, 5.85, 4.0)
arrow(ax, 9.65, 4.9, 9.65, 4.0)
arrow(ax, 3.7, 5.45, 4.2, 5.45, color=BLUE, ls="--")
arrow(ax, 7.5, 5.45, 8.0, 5.45, color=BLUE, ls="--")
# bottom notes
ax.text(6, 1.85, "原始代码：39 个 Java 类、104 个资源文件；数据经 ContentProvider + SQLite 持久化",
        ha="center", fontsize=10, color="#404040")
ax.text(6, 1.45, "维护新增：AI 摘要走 HTTPS 调用，Key 由构建环境注入；复制便签使用系统剪贴板",
        ha="center", fontsize=10, color=ORANGE)
ax.text(6, 0.55, "课程作业：开源软件泛读、标注、质量分析与维护", ha="center", fontsize=9, color="#808080")
plt.tight_layout()
fig.savefig(os.path.join(OUT, "architecture.png"), dpi=180, bbox_inches="tight", facecolor="white")
plt.close(fig)

# 2. 用例图
fig, ax = plt.subplots(figsize=(11, 6.8))
ax.set_xlim(0, 11); ax.set_ylim(0, 7); ax.axis("off")
ax.text(5.5, 6.72, "便签应用用例图", ha="center", va="top", fontsize=18, fontweight="bold", color=BLUE)
# actor
ax.add_patch(Circle((1.0, 4.1), 0.18, fill=False, lw=1.5, color=GRAY))
ax.plot([1.0, 1.0], [3.92, 3.2], color=GRAY, lw=1.5)
ax.plot([0.7, 1.3], [3.65, 3.65], color=GRAY, lw=1.5)
ax.plot([1.0, 0.72], [3.2, 2.75], color=GRAY, lw=1.5)
ax.plot([1.0, 1.28], [3.2, 2.75], color=GRAY, lw=1.5)
ax.text(1.0, 2.45, "用户", ha="center", fontsize=11, color=GRAY)
# system boundary
ax.add_patch(FancyBboxPatch((2.4, 0.7), 7.9, 5.5, boxstyle="round,pad=0.02",
                            fill=False, edgecolor=BLUE, linewidth=1.5))
ax.text(6.35, 5.95, "MiCode Notes", ha="center", fontsize=12, color=BLUE, fontweight="bold")
use_cases = [
    ("新建 / 编辑便签", 4.1, 4.9, 2.6, 0.7),
    ("浏览 / 搜索便签", 4.1, 3.8, 2.6, 0.7),
    ("设置提醒", 4.1, 2.7, 2.6, 0.7),
    ("AI 摘要（新增）", 7.5, 4.9, 2.3, 0.7),
    ("复制便签（新增）", 7.5, 3.8, 2.3, 0.7),
    ("同步 / 备份", 7.5, 2.7, 2.3, 0.7),
]
for text, x, y, w, h in use_cases:
    ax.add_patch(Ellipse((x + w / 2, y + h / 2), w, h, facecolor=LIGHT, edgecolor=BLUE, linewidth=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=9.5)
    arrow(ax, 1.35, 4.0, x, y + h / 2, color=GRAY, style="-")
fig.savefig(os.path.join(OUT, "usecase.png"), dpi=180, bbox_inches="tight", facecolor="white")
plt.close(fig)

# 3. 核心类图
fig, ax = plt.subplots(figsize=(13, 7.2))
ax.set_xlim(0, 13); ax.set_ylim(0, 7.2); ax.axis("off")
ax.text(6.5, 7.0, "核心类关系（简化）", ha="center", va="top", fontsize=18, fontweight="bold", color=BLUE)
box(ax, 0.3, 4.7, 3.2, 1.55, "NoteEditActivity", ["+ onCreate()", "+ onOptionsItemSelected()", "+ requestAiSummary()", "+ copyNoteToClipboard()"])
box(ax, 4.8, 4.7, 3.2, 1.55, "WorkingNote", ["- mNote : Note", "+ load()", "+ getContent()", "+ saveNote()"])
box(ax, 9.3, 4.7, 3.2, 1.55, "Note", ["- mId : long", "- mContent : String", "+ getContent()", "+ setContent()"])
box(ax, 0.3, 1.6, 3.2, 1.6, "NotesListActivity", ["+ onCreate()", "+ onOptionsItemSelected()", "+ showNote()"])
box(ax, 4.8, 1.6, 3.2, 1.6, "NotesProvider", ["+ query()", "+ insert()", "+ update()", "+ delete()"])
box(ax, 9.3, 1.6, 3.2, 1.6, "NotesDatabaseHelper", ["- DATABASE_NAME", "+ onCreate()", "+ onUpgrade()"])
# edges
arrow(ax, 3.5, 5.45, 4.8, 5.45, color=BLUE)
arrow(ax, 8.0, 5.45, 9.3, 5.45, color=BLUE)
arrow(ax, 1.9, 4.7, 1.9, 3.2, color=BLUE)
arrow(ax, 3.5, 2.4, 4.8, 2.4, color=BLUE)
arrow(ax, 8.0, 2.4, 9.3, 2.4, color=BLUE)
arrow(ax, 5.4, 4.7, 5.4, 3.2, color=GRAY, ls="--")
ax.text(3.7, 5.62, "使用", fontsize=9, color=BLUE)
ax.text(8.2, 5.62, "聚合", fontsize=9, color=BLUE)
ax.text(5.55, 3.95, "持久化", fontsize=9, color=GRAY)
plt.tight_layout()
fig.savefig(os.path.join(OUT, "classdiagram.png"), dpi=180, bbox_inches="tight", facecolor="white")
plt.close(fig)

# 4. 维护后新增/修改类图
fig, ax = plt.subplots(figsize=(12, 6.5))
ax.set_xlim(0, 12); ax.set_ylim(0, 6.5); ax.axis("off")
ax.text(6, 6.3, "维护后的关键变化", ha="center", va="top", fontsize=18, fontweight="bold", color=ORANGE)
box(ax, 0.4, 3.3, 3.3, 1.8, "NoteEditActivity", ["菜单新增：", "AI summary", "Copy note", "异步调用 + UI 回调"], color=LIGHT, edge=BLUE)
box(ax, 4.3, 3.3, 3.3, 1.8, "LlmSummaryClient（新增）", ["HTTPS POST", "DeepSeek chat", "Key 从 BuildConfig 读取"], color=ORANGE_LIGHT, edge=ORANGE, title_color=ORANGE)
box(ax, 8.2, 3.3, 3.3, 1.8, "GTaskASyncTask（修复）", ["Notification.Builder", "替代 setLatestEventInfo", "兼容 compileSdk 34"], color="#E2F0D9", edge="#548235", title_color="#375623")
box(ax, 2.3, 0.7, 3.4, 1.35, "系统剪贴板", ["ClipboardManager", "复制正文"], color="#FFF2CC", edge="#BF9000", title_color="#7F6000")
box(ax, 6.5, 0.7, 3.4, 1.35, "DeepSeek API", ["HTTPS", "返回摘要"], color="#F2F2F2", edge="#7F7F7F", title_color="#404040")
arrow(ax, 3.7, 4.2, 4.3, 4.2, color=ORANGE)
arrow(ax, 2.1, 3.3, 3.0, 2.05, color=GRAY)
arrow(ax, 5.9, 3.3, 8.0, 2.05, color=GRAY)
plt.tight_layout()
fig.savefig(os.path.join(OUT, "maintenance.png"), dpi=180, bbox_inches="tight", facecolor="white")
plt.close(fig)

print("OK")

