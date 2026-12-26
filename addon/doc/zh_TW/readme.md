# MathCAT

*本頁為機器翻譯（AI），尚未經過譯者審閱。原文為[英文版](https://github.com/daisy/MathCATForPython/blob/main/readme.md)。*

* 作者：Neil Soiffer
* NVDA 相容性：2025.1 或更新版本。同一個附加元件同時適用於 32 位元和 64 位元的 NVDA。
* 下載[穩定版（0.7.7）][1]
* 下載[候選發行版（0.7.9-rc.1）][2]

由於 MathPlayer 已不再受到支援，MathCAT 將取代 MathPlayer。MathCAT 從 MathML 產生語音和點字。MathCAT 產生的數學語音加入了韻律，聽起來更自然。可以使用與 MathPlayer 相同的命令，以三種模式導覽語音。此外，目前的導覽節點會在點字顯示器上標示出來。

支援的語言有：中文（簡體）、中文（繁體）、英文、芬蘭文、
法文、德文、希臘文、匈牙利文、印尼文、日文、挪威文、波斯文、波蘭文、
葡萄牙文（巴西）、俄文、西班牙文、瑞典文和越南文。

支援的點字碼有：Nemeth、UEB Technical、CMU（西班牙文/葡萄牙文），
以及法文、俄文、瑞典文和越南文點字碼標準。
也支援用於 ASCIIMath 和 LaTeX 數學標記的德國/奧地利點字碼標準。

其他語言和點字碼的翻譯正在進行中。

MathCAT 有許多控制語音、導覽和點字的設定選項。
其中很多可以在 MathCAT 設定對話方塊（位於 NVDA 的「偏好設定」選單中）中設定。
關於這些設定的更多資訊，請參閱 [MathCAT 文件](https://nsoiffer.github.io/MathCAT/users.html)（英文）。
文件中有一個連結，指向[列出 MathCAT 所有導覽命令的表格](https://nsoiffer.github.io/MathCAT/nav-commands.html)。

注意：MathCAT 是一個從 MathML 產生語音和點字的通用函式庫。除了 NVDA 之外，其他輔助科技專案也在使用它。關於 MathCAT 專案的整體資訊，請參閱 [MathCAT 文件首頁](https://nsoiffer.github.io/MathCAT)。

誰應該使用 MathCAT：

* 使用受支援的語言或點字碼之一的人。
* 需要高品質 Nemeth 點字的人（MathPlayer 的 Nemeth 是以 liblouis 的 Nemeth 產生功能為基礎，而後者有許多在技術上難以修正的嚴重錯誤）。
* 使用 Eloquence 語音的人。
* 閱讀由開啟標記（tagging）的 LaTeX 產生的 PDF 或 HTML 文件的人。這些文件使用了 MathML 的一項新功能來表達作者的意圖，可以改善語音。

誰不應該使用 MathCAT：

* 比較喜歡 Access8Math 的人（不論是因為語音或其他功能）。

## MathCAT 更新記錄

### 版本 0.7.9（候選發行版 1）

以下是自 0.7.7 版以來的變更。

#### 給使用者的主要變更

* **語音**
  * 新增語言：**日文**、**簡體中文**和**波斯文**
  * **西班牙文**、**挪威文**、**俄文**、**波蘭文**、**匈牙利文**和**瑞典文**有大幅更新
  * 單位和貨幣的辨識與朗讀改善許多
  * 所有語言都能朗讀長除法以及直式加法/減法
* **點字**
  * 大量 **Nemeth** 修正，已對照 2022 年 Nemeth 點字碼的範例檢查
  * **UEB** 已更新至最新的 Guidance for Technical Material (GTM)
  * **CMU** 的涵蓋範圍大幅提升
  * 修正了所有點字碼中的草寫體（script）字母
* **導覽**
  * 聯立方程式逐一方程式導覽
  * 略過不朗讀任何內容的元素
  * 長除法和直式計算可以依數字、列和欄導覽
* **NVDA 附加元件**
  * **語言：自動** 現在會為每個運算式分別判斷語言
  * 數學點字在原位置更新
  * 在 NVDA 的 **beta** 頻道發行
* **可靠性**
  * 非常大或巢狀很深的數學內容不會再讓 MathCAT 卡住或當掉

關於此版本及先前版本的所有細節，請參閱[英文更新記錄](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log)。

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
