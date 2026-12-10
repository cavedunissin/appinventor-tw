---
title: "Canvas的Flung(揮過)事件"
---

# Canvas的Flung(揮過)事件

`Canvas`畫布元件 / Sprite動畫元件於 2012/9/11的V129版更新後，新增了「`Flung`（揮過）」，「`TouchDown`（手指壓下）」與「`TouchUp`（手指拿起）」等事件，相較於之前Canvas無法偵測手指拿起的狀況，現在已經完全對應到Android的觸碰事件了！大家一定要好好運用這些事件喲

當手指快速揮過Canvas或`ImageSprite`元件的時候就會觸發`Flung`事件，除了回傳手指坐標之外，還會回傳X, `Y`方向的速度，這樣就不用自己算得很辛苦了。

![](/images/c70b05bf19e125e6.png)
