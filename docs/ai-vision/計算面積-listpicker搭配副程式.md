---
title: "計算面積 (ListPicker搭配副程式)"
---

# 計算面積 (ListPicker搭配副程式)

本範例使用`ListPicker`搭配副程式來呈現不同形狀面積的計算方式, 在同一個副程式中使用不同參數來達成.

副程式 area, 有 base, height與x 三個參數. 呼叫之後回傳 x * base * height.

![](/images/e77da556cd796cd4.png)

宣告shape清單(1D array), 包含tri, rect 兩個字串.

![](/images/a334a5ae5f6667cb.png)

在程式初始化時指定`ListPicker`內容為shape清單

![](/images/002363cf189fc618.png)

點選`ListPicker`之後根據選擇結果更改Listpicker上的文字

![](/images/ceb837888b73c817.png)

![](/images/18570ee7df8a5424.png)

按下`Button`後呼叫area副程式計算面積. 如果點選 tri. 代表計算三角形面積, 算式為 0.5 * `TextBox1.Text` * `TextBox2.Text` 

點選 rect. 代表計算矩形面積, 算式為 1 * `TextBox1.Text` * `TextBox2.Text`

![](/images/2452af917b5743cd.png)

選擇後的運算結果

![](/images/44e52215267fa1e0.png)

![](/images/af09fe6ac98a402e.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/17vXHvMpq4E0lyLULAjIHopPVsKeK9BZ4)
:::
