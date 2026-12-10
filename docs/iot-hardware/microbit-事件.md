---
title: "Micro:bit 事件"
---

# Micro:bit 事件

## Microbit_Event ??

### 屬性

- 

  - BluetoothDevice – 連接至micro:bit 裝置之BluetoothLE元件。

![](/images/404289eb9ad591b9.png)

### 方法

- 

  - ReadTemperature – Read a single sample of temperature data from the micro:bit. On successful read, the [TemperatureDataReceived](https://iot.appinventor.mit.edu/#TemperatureDataReceived) event will be run.
  - ReadTemperaturePeriod – Read the current report rate for the micro:bit's 溫度感測器. After the period is read, it will be received by the[TemperaturePeriodReceived](https://iot.appinventor.mit.edu/#TemperaturePeriodReceived) event.
  - RequestTemperatureUpdates – Request notifications of changes in the micro:bit's 溫度感測器. Changes in the temperature will be reported at a rate determined by the last period value set by a call to [WriteTemperaturePeriod](https://iot.appinventor.mit.edu/#WriteTemperaturePeriod). Temperature data will be reported through the[TemperatureDataReceived](https://iot.appinventor.mit.edu/#TemperatureDataReceived) event.
  - StopTemperatureUpdates – Stop receiving updates from the micro:bit's 溫度感測器. Note that there may be pending messages from the device that will still be reported through the [TemperatureDataReceived](https://iot.appinventor.mit.edu/#TemperatureDataReceived) event.
  - WriteTemperaturePeriod – Use the WriteTemperaturePeriod method to change how frequently the micro:bit sends temperature data to App Inventor. The period is measured in milliseconds.

    - 參數：

      - temperature_period_value ([number](https://appinventor.mit.edu/explore/ai2/support/blocks/math.html#number)) — The new reporting period for the micro:bit's 溫度感測器.

![](/images/d67a3fbd8cc0db42.png)

![](/images/48ab99938e1678cf.png)

![](/images/fb868b45354023f1.png)

![](/images/6ffb9b371048116c.png)

![](/images/6b0d0e3e77ba6bf4.png)

![](/images/60312b3e57463c16.png)

![](/images/408f1bc3509f631d.png)

![](/images/8863fee2d197d90e.png)

### 事件

- 

  - TemperaturePeriodReceived – The TemperaturePeriodReceived event is run after the micro:bit's temperature reporting period is read from the device.

    - 參數：

      - temperature_period_value ([number](https://appinventor.mit.edu/explore/ai2/support/blocks/math.html#number)) — The current reporting interval for the micro:bit's 溫度感測器。

  - TemperatureReceived – The TemperatureReceived event is run whenever temperature samples are received from the micro:bit. This is usually a result of performing a [read](https://iot.appinventor.mit.edu/#ReadTemperature) or [request updates](https://iot.appinventor.mit.edu/#RequestTemperatureUpdates) operation. The temperature value is measured in degrees Celsius.

    - 參數：

      - temperature_value ([number](https://appinventor.mit.edu/explore/ai2/support/blocks/math.html#number)) — The temperature measured by the micro:bit，單位為攝氏度。

  - WroteTemperaturePeriod – The WroteTemperaturePeriod event is run after the micro:bit's temperature reporting period is written to the device.

    - 參數：

      - temperature_period_value ([number](https://appinventor.mit.edu/explore/ai2/support/blocks/math.html#number)) — The new reporting interval for the micro:bit's 溫度感測器。

![](/images/0c9b7ebacddc0f00.png)

![](/images/9382738f2fbc1004.png)

![](/images/842242c0702a6ab2.png)

![](/images/e70d3738b8c6f5dc.png)
