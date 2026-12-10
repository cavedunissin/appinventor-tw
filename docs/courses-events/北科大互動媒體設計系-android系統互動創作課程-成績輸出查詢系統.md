---
title: "成績輸出查詢系統"
---

# 成績輸出查詢系統

說明:此系統需包含以下功能

1. 班上共10人，或自定人數 

2. 共有國語、數學兩科成績 

3. 按上一筆、下一筆按鈕可顯示對應座號的成績 

4. 顯示按鈕式顯示全班成績 

5. 可輸入、更新，但不需要刪除。

6. 可抓出不及格名單並寄送 email 到對應email，email address請自定 

7. 計算平均鈕按下可分別計算國語、數學與綜合平均 

注意事項:

1. 如有任一科為零分代表無成績，此時不可計算平均

2. 輸入成績時要能檢查上下限0~100，不可輸入文字。

![](/images/d36e03a76423fd42.png)

![](/images/33d91a6da7f0113a.png)

首先宣告陣列清單

![](/images/195d867100f3b111.png)

上下筆查看資料寫法(此列出下一筆)

![](/images/02708e02d833cc72.png)

顯示所有成績寫法(運用副程式)，右方為一開始顯示第一筆資料

![](/images/731a45a3a0304b41.png)

輸入更改成績，用按鈕分開國文與數學成績輸入，並限定輸入範圍與使用`Notifier`提醒

![](/images/7c93c5fcdebe5f8e.png)

計算平均，若有一科為0分則用Notifier顯示並不計算

![](/images/e1fe94cb100b8637.png)

使用foreach抓取不及格名單，並用`ActivityStarter`設定寄email

![](/images/5ac934129bdef3d9.png)

![](/images/c4a3a80d33be814d.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1rYvDQ6ADH6HU1EoZ3qm1eMHhCCJyUI-2)
:::
