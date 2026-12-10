---
title: "Lego Ev3ColorSensor 樂高EV3機器人- 顏色感測器元件"
---

# Lego Ev3ColorSensor 樂高EV3機器人- 顏色感測器元件

EV3機器人- 顏色感測器元件

EV3顏色感測器可說是最常用的感測器，常用於機器人循跡，共有三種模式：

- 反射光模式(Reflected)：在前端LED發亮的情況下偵測反射光強度，數值為0(最暗)~100(最亮)。
- 環境光模式(Ambient)：在前端LED不發亮的情況下偵測反射光強度，數值為0(最暗)~100(最亮)。
- Color：回傳所辨識的顏色，共有 no color、black、blue、green、yellow、red、white與 brown等顏色。

請注意顏色感測器的效果與周遭光源、受測物距離與表面材質有相當大的關係。

ColorChangedEventEnable

啟動或關閉顏色改變事件，true為啟動，false為關閉。

但DetectColor屬性需設為True且已偵測到顏色改變才會觸發事件。

![](/images/de79b23f721f5f4f.png)

BottomOfRange

設定用於低於下限、範圍內與高於上限等顏色感測器事件的下限值，參數為整數。

![](/images/c40522323ee05a03.png)

`BluetoothClient`

設定本元件所連結的`BluetoothClient`元件，也就是EV3主機

事件

WithinRange

光值落在上限與下限之間時，呼叫本事件

![](/images/6e330ab55de02881.png)

![](/images/e87f0c67fc411a76.png)

BelowRangeEventEnable

啟動或關閉顏色感測器的低於下限事件，true為啟動，false為關閉

![](/images/88c7d64c74009da1.png)

ColorChanged

顏色改變時，呼叫本事件。當 DetectColor屬性設為 False

或 ColorChangedEventEnabled屬性設為False時，

ColorChange事件都不會啟動。

AboveRangeEventEnable

啟動或關閉顏色感測器的高於上限事件，true為啟動，false為關閉

![](/images/15cd653f3fc18189.png)

![](/images/8fc9b22c90d4c8c2.png)

SetReflectedMode

設定為反射光偵測模式

BelowRange

光值低於下限時，呼叫本事件

![](/images/f8ce2b44a650aa52.png)

![](/images/0bd4924dfd0ca87b.png)

SetColorMode

設定為顏色偵測模式

![](/images/8e33d4cf3b1a2552.png)

AboveRange

光值高於上限時，呼叫本事件

SetAmbientMode

設定為環境光偵測模式

![](/images/2c388338ed32a1b6.png)

![](/images/74569796b199b650.png)

GetLightLevel

以百分比回傳當下的光值，-1代表無法讀取感測器

方法

WithinRangeEventEnabled

啟動或關閉顏色感測器的低於下限事件，true為啟動，false為關閉

![](/images/245fa216c8a360b6.png)

![](/images/fef77e398ed39b34.png)

GetColorName

偵測顏色，回傳值為"No Color (無顏色)", "Black(黑色)", ""Blue

(藍色)", "Green(綠色)", "Yellow(黃色)", "Red(紅色)",

"White(白色)" 與"Brown(棕色)"

TopOfRange

設定取用於低於下限、範圍內與高於上限等顏色感測器事件的上限邊界值，參數為整數。例如將本指令參數設為70時，就會在顏色感測器偵測到高於70的光值時啟動 AboveRange事件。

![](/images/4d64fa31cde66a7c.png)

![](/images/d58ff000bc0d06d4.png)

![](/images/8225111c2dbb58cc.png)

Mode

設定現在的顏色感測器模式，參數為文字之 reflected、ambient 與 color

![](/images/b67d1f380b108d6c.png)
