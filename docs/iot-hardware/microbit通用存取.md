---
title: "Micro:bit通用存取"
---

# Micro:bit通用存取

## Microbit_GenericAccess ??

圖都要換掉，並複製相關說明

### 屬性

- 

  - BluetoothDevice – 連接至micro:bit 裝置之BluetoothLE元件。

![](/images/87544f1f63fdcf04.png)

### 方法

- 

  - ReadAppearance – ??。成功讀取之後會自動呼叫DFUControlReceived事件。

![](/images/8a6aaf6ff6b6b628.png)

- 

  - ReadDeviceName – ??。成功讀取之後會自動呼叫DFUWroteDFUControl事件。

![](/images/17f441c5a28ce7df.png)

- 

  - ReadPeripheralPreferedCnnectionParameteres – ??。成功讀取之後會自動呼叫DFUWroteDFUControl事件。

![](/images/8a7fed0b82fbd08b.png)

### 事件

- 

  - AppearanceReceived – ??就會自動呼叫本事件。

    - 參數：

      - Category([?](https://appinventor.mit.edu/explore/ai2/support/blocks/listsU.html#makealist)) — ??

![](/images/9276acd5d5144396.png)

- 

  - DeviceNameReceived – ??就會自動呼叫本事件。

    - 參數：

      - Name(?ext) — ??。

![](/images/9b7dd8a29e907083.png)

PeripheralPreferedCnnectionParameteresReceived – ??就會自動呼叫本事件。

參數：

- 

  - dfu_control([?](https://appinventor.mit.edu/explore/ai2/support/blocks/listsU.html#makealist)) — ?
  - ddfu_controlu_control([?](https://appinventor.mit.edu/explore/ai2/support/blocks/listsU.html#makealist)) — ?
  - Slave_Latency([?](https://appinventor.mit.edu/explore/ai2/support/blocks/listsU.html#makealist)) — ?
  - Connection_Supervision_Timeout_Multiplier([?](https://appinventor.mit.edu/explore/ai2/support/blocks/listsU.html#makealist)) — ?

![](/images/69a6dba889e1cafa.png)
