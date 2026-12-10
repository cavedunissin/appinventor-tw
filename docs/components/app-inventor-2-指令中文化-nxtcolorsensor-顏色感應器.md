---
title: "App Inventor 2 指令中文化 NxtColorSensor 顏色感應器"
---

# App Inventor 2 指令中文化 NxtColorSensor 顏色感應器

`NxtColorSensor` 顏色感應器

功能

`NxtColorSensor` 元件可用來控制樂高NXT 機器人上的觸碰感應器。

屬性

`BluetoothClient`

用於通訊的`BluetoothClient` 元件，必須在Designer 中設定。

SensorPort

感應器所連接的輸入端，必須在Designer 中設定。

DetectColor

設定顏色感應器要偵測顏色或是光值。設定為true 代表應偵測顏色變化，反之則如同光感應器一樣偵測光值變化。

如果DetectColor 屬性設定為 True，那麼BelowRangeWithinRange、AboveRange 等事件都不會被呼叫，感應器前端也不會發光。

如果DetectColor 屬性設定為 False，則ColorChanged 事件不會被呼叫。

`NxtColorSensor.DetectColor`：取得顏色感應器要偵測顏色或是光值。

Set `NxtColorSensor.DetectColor`：設定顏色感應器要偵測顏色或是光值。

WithinRangeEventEnabled

決定當DetectColor 屬性設定為false 且光值介於BottomOfRange 與TopOfRange 時，是否呼叫WithinRange 事件。

`NxtColorSensor.WithinRangeEventEnabled`：取得當光值介於BottomOfRange 與TopOfRange 之間時，是否呼叫WithinRange 事件。

Set `NxtColorSensor.WithinRangeEventEnabled`：設定當光值介於BottomOfRange 與TopOfRange 之間時，是否呼叫WithinRange 事件。

![](/images/7ce66a7fcd8aa3c3.png)

AboveRangeEventEnabled

決定當DetectColor 屬性設定為false 且光值高於TopOfRange 時，是否呼叫

`NxtColorSensor.AboveRangeEventEnabled`：取得當光值超過TopOfRange 時，是否呼叫AboveRange 事件。

Set `NxtColorSensor.AboveRangeEventEnabled`：設定當光值超過TopOfRange 時，是否呼叫AboveRange 事件。

![](/images/a113997a2815c2e7.png)

![](/images/fc98efa1f0270f6a.png)

ColorChangedEventEnabled

當DetectColor 屬性設定為true 且偵測到的顏色發生變化時，設定是否呼叫ColorChanged事件。

`NxtColorSensor.ColorChangedEventEnabled`：取得是否呼叫ColorChanged事件。

Set `NxtColorSensor.ColorChangedEventEnabled`：設定是否呼叫ColorChanged事件。

事件

ColorChanged(number color)

偵測到的顏色已改變。

when `NxtColorSensor.ColorChanged` : 如果DetectColor 或ColorChangedEventEnabled 屬性任一項設定為 False，ColorChanged 事件不會發生。

![](/images/166cb2b194362910.png)

![](/images/cb92230031b8a1e6.png)

GenerateColor

設定顏色感應器是否會發光，只接受紅綠藍等三種顏色，這也是顏色感應器所能產生的

三種顏色。當DetectColor 屬性設定為true 時，顏色感應器不會發光。

`NxtColorSensor.GenerateColor`：取得顏色感應器是否會發光。

Set `NxtColorSensor.GenerateColor`：設定顏色感應器是否會發光。

BelowRange

when `NxtColorSensor.BelowRange` : 光值已經低於指定範圍。

如果DetectColor 屬性設定為 True 或BelowRangeEventEnabled 屬性設定為 False，Below-Range 事件不會發生。

![](/images/7e83efb2777b7bdf.png)

![](/images/dad5089b56e4d37e.png)

BottomOfRange

BelowRange、WithinRange 和AboveRange 等事件的最小值。

`NxtColorSensor.BottomOfRange`：取得BelowRange、WithinRange 和AboveRange 等事件的最小值。

Set `NxtColorSensor.BottomOfRange`：設定BelowRange、WithinRange 和AboveRange 等事件的最小值。

WithinRange

when `NxtColorSensor.WithinRange` : 光值介於指定範圍之間。

如果DetectColor 屬性設定為 True 或BelowRangeEventEnabled 屬性設定為 False，Below-Range 事件不會發生。

![](/images/042db4dd156616fc.png)

![](/images/213ecb49e4c54bc5.png)

AboveRange

when `NxtColorSensor.AboveRange` : 光值已經高於指定範圍。

如果DetectColor 屬性設定為 True 或AboveRangeEventEnabled 屬性設定為 False，AboveRange 事件不會發生

TopOfRange

BelowRange、WithinRange 和AboveRange 等事件的最大值。

`NxtColorSensor.TopOfRange`：取得BelowRange、WithinRange 和AboveRange 等事件的最大值。

Set `NxtColorSensor.TopOfRange`：設定BelowRange、WithinRange 和AboveRange 等事件的最大值。

![](/images/a024ad1edd34b15a.png)

![](/images/c1939163496c889f.png)

方法

GetColor

`NxtColorSensor.GetColor` : 回傳所偵測到的顏色，如果回傳值為none 代表無法辨識顏色或因為DetectColor 屬性設定為false 所導致。

BelowRangeEventEnabled

決定當DetectColor 屬性設定為false 且光值低於BottomOfRange 時，是否呼叫Below-

Range 事件。

`NxtColorSensor.BelowRangeEventEnabled`：取得當光值低於BottomOfRange 時，是否呼叫BelowRange 事件。

Set `NxtColorSensor.BelowRangeEventEnabled`：設定當光值低於BottomOfRange 時，是否呼叫BelowRange 事件。

![](/images/b444779214a8b985.png)

GetLightLevel

`NxtColorSensor.GetLightLevel` : 回傳光值強度，這是一個介於0 到1023 之間的整數，如果回傳-1 代表無法讀取光值或因為DetectColor 屬性設定為true 所導致。

![](/images/7ebb80a352b042de.png)

![](/images/031d461063e24629.png)
