---
title: "Micro:bit溫度感測器"
---

# Micro:bit溫度感測器

## Microbit_Temperature 元件可設定BBC micro:bit開發板上的溫度感測器，並，並接收單筆或多筆溫度值。

溫度感測器的讀取速度(report rate，或稱period)決定了發送資料給App Inventor的頻率。

參考資料：

- 

  - Download a [sample project](https://iot.appinventor.mit.edu/assets/samples/MicrobitTemperature.aia) for the micro:bit temperature sensor.
  - View the [how to instructions](https://iot.appinventor.mit.edu/assets/howtos/MIT_App_Inventor_Microbit_Temperature.pdf) for the micro:bit temperature sensor.

### 屬性

- 

  - BluetoothDevice – 連接至micro:bit 裝置之BluetoothLE元件。

### 方法

- 

  - ReadTemperature – 讀取單筆溫度值。成功讀取溫度值之後會自動呼叫[TemperatureDataReceived](https://iot.appinventor.mit.edu/#TemperatureDataReceived)事件。

- 

  - ReadTemperaturePeriod – 讀取取得溫度感測器當下的讀取速度。成功取得讀取速度之後會自動呼叫[TemperaturePeriodReceived](https://iot.appinventor.mit.edu/#TemperaturePeriodReceived)事件。

- 

  - RequestTemperatureUpdates – 要求關於micro:bit溫度感測器數值變化的通知。方位角變化會以[WriteTemperaturePeriod](https://iot.appinventor.mit.edu/#WriteTemperaturePeriod)方法所設定的速度來回傳。溫度資料會由[TemperatureDataReceived](https://iot.appinventor.mit.edu/#TemperatureDataReceived)事件回傳。

- 

  - StopTemperatureUpdates – 停止接收來自micro:bit溫度感測器的更新。請注意可能會有來自裝置的pending messages，所以仍有可能觸發[TemperatureDataReceived](https://iot.appinventor.mit.edu/#TemperatureDataReceived)事件

- 

  - WriteTemperaturePeriod – 本方法可設定micro:bit發送溫度感測器資料給App Inventor的時間間隔。period單位為毫秒。

    - 參數：

      - temperature_period_value ([數字](/components/app-inventor-2-指令中文化-數學-math-指令區)) — 所要設定的溫度感測器讀取速度，單位為毫秒。

### 事件

- 

  - TemperaturePeriodReceived – 收到來自micro:bit的溫度讀取速度之後就會自動呼叫本事件。

    - 參數：

      - temperature_period_value ([數字](/components/app-inventor-2-指令中文化-數學-math-指令區)) — micro:bit溫度感測器現在的讀取速度。

- 

  - TemperatureReceived – 收到來自micro:bit的溫度值之後就會自動呼叫本事件。這通常是執行[read](https://iot.appinventor.mit.edu/#ReadTemperature)或[request updates](https://iot.appinventor.mit.edu/#RequestTemperatureUpdates)操作的結果。單位為攝氏度。

    - 參數：

      - temperature_value ([數字](/components/app-inventor-2-指令中文化-數學-math-指令區)) — micro:bit量測到的溫度，單位為攝氏度。

- 

  - WroteTemperaturePeriod – 成功對micro:bit寫入新的讀取速度之後，就會自動呼叫本事件。

    - 參數：

      - temperature_period_value ([數字](/components/app-inventor-2-指令中文化-數學-math-指令區)) — 所要設定的溫度感測器讀取速度。
