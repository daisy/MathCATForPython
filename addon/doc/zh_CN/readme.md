# MathCAT

*本页为机器翻译（AI），尚未经过译者审校。原文为[英文版](https://github.com/daisy/MathCATForPython/blob/main/readme.md)。*

* 作者：Neil Soiffer
* NVDA 兼容性：2025.1 或更高版本。同一个插件同时适用于 32 位和 64 位 NVDA。
* 下载[稳定版（0.7.7）][1]
* 下载[候选发布版（0.7.9-rc.1）][2]

由于 MathPlayer 已不再受支持，MathCAT 将取代 MathPlayer。MathCAT 根据 MathML 生成语音和盲文。MathCAT 生成的数学语音加入了韵律，听起来更自然。可以使用与 MathPlayer 相同的命令，以三种模式浏览语音。此外，当前导航节点会在盲文点显器上标示出来。

支持的语言有：中文（简体）、中文（繁体）、英语、芬兰语、
法语、德语、希腊语、匈牙利语、印尼语、日语、挪威语、波斯语、波兰语、
葡萄牙语（巴西）、俄语、西班牙语、瑞典语和越南语。

支持的盲文代码有：Nemeth、UEB Technical、CMU（西班牙语/葡萄牙语），
以及法语、俄语、瑞典语和越南语盲文代码标准。
还支持用于 ASCIIMath 和 LaTeX 数学标记的德国/奥地利盲文代码标准。

其他语言和盲文代码的翻译正在进行中。

MathCAT 有许多控制语音、导航和盲文的设置选项。
其中很多可以在 MathCAT 设置对话框（位于 NVDA 的“选项”菜单中）中设置。
有关这些设置的更多信息，请参阅 [MathCAT 文档](https://nsoiffer.github.io/MathCAT/users.html)（英文）。
文档中有一个链接，指向[列出 MathCAT 所有导航命令的表格](https://nsoiffer.github.io/MathCAT/nav-commands.html)。

注意：MathCAT 是一个根据 MathML 生成语音和盲文的通用库。除 NVDA 外，其他辅助技术项目也在使用它。有关 MathCAT 项目的总体信息，请参阅 [MathCAT 文档主页](https://nsoiffer.github.io/MathCAT)。

谁应该使用 MathCAT：

* 使用受支持的语言或盲文代码之一的人。
* 需要高质量 Nemeth 盲文的人（MathPlayer 的 Nemeth 基于 liblouis 的 Nemeth 生成，后者有许多在技术上难以修复的严重错误）。
* 使用 Eloquence 语音的人。
* 阅读由开启了标记（tagging）的 LaTeX 生成的 PDF 或 HTML 文档的人。这些文档使用了 MathML 的一项新功能来表达作者意图，可以改进语音。

谁不应该使用 MathCAT：

* 更喜欢 Access8Math 的人（无论是因为语音还是其他功能）。

## MathCAT 更新日志

### 版本 0.7.9（候选发布版 1）

以下是自 0.7.7 版以来的变化。

#### 面向用户的主要变化

* **语音**
  * 新增语言：**日语**、**简体中文**和**波斯语**
  * **西班牙语**、**挪威语**、**俄语**、**波兰语**、**匈牙利语**和**瑞典语**有大量更新
  * 单位和货币的识别和朗读好了很多
  * 所有语言都能朗读长除法以及竖式加法/减法
* **盲文**
  * 大量 **Nemeth** 修复，已对照 2022 年 Nemeth 代码的示例检查
  * **UEB** 已更新到最新的 Guidance for Technical Material (GTM)
  * **CMU** 的覆盖范围大大提高
  * 修复了所有盲文代码中的花体（script）字母
* **导航**
  * 方程组按一个方程一个方程地浏览
  * 跳过不朗读任何内容的元素
  * 长除法和竖式计算可以按数字、行和列浏览
* **NVDA 插件**
  * **语言：自动** 现在会为每个表达式分别判断语言
  * 数学盲文在原位置更新
  * 在 NVDA 的 **beta** 频道发布
* **可靠性**
  * 非常大或嵌套很深的数学内容不会再让 MathCAT 卡住或崩溃

有关此版本及早期版本的全部细节，请参阅[英文更新日志](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log)。

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
