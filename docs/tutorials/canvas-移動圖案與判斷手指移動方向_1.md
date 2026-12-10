---
title: "Canvas 移動圖案與判斷手指移動方向"
---

# Canvas 移動圖案與判斷手指移動方向

[請先閱讀本篇來理解 Canvas的 Flung(揮過) 事件。](/tutorials/canvas的flung揮過事件)

使用 `Canvas`的 `Flung`事件來判斷手指移動的方向。當手指頭移動時，鋼鐵人icon (`ImageSprite`) 會跟著移動，並會跟著軌跡畫線。

使用`Flung`事件中的`X`方向速度 (xvel) 與 Y方向速度 (yvel) 來判斷手指頭移動方向，並顯示 Up, Down, Right, Left 等資訊。

![](/images/92b62e90785fb9b6.png)

![](/images/6b98abdfb350742a.png)

在`Dragged`事件中來畫線 ( DrawLine指令) 並移動 `ImageSprite`元件 (MoveTo指令).

![](/images/412cfbb2e183079e.png)

如果 xvel 絕對值大於 yvel 絕對值，代表水平移動量大於垂直移動量，視為水平移動。反之則垂直移動。

接續判斷 xvel 如果大於0，代表手指頭由左往右移動，此時判斷為向右移動，顯示[Right]字樣。

使用 `Notifier` 在手指頭往上移動時，跳出一個視窗來顯示資訊 (ShowMessageDialog) 。

![](/images/5aa0ded8c0eb6dbf.png)

![](/images/9ded5f05d90c056e.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1hQ6XD6o4GMW6qv_CTQ89e0B-L3ypWGJJ)
:::
