---
title: "Micro:bit DFU控制"
---

# Micro:bit DFU控制

## Microbit_DfuContol ??

圖都要換掉，並複製相關說明

### 屬性

- 

  - BluetoothDevice – 連接至micro:bit 裝置之BluetoothLE元件。

![](/images/a029bbacd9881a97.png)

### 方法

- 

  - ReadDFUControl – ??。成功讀取之後會自動呼叫DFUControlReceived事件。

![](/images/592787c67a6691ba.png)

- 

  - WriteDFUControl – ??。成功讀取之後會自動呼叫DFUWroteDFUControl事件。

![](/images/e1a64242f492e9ab.png)

### 事件

- 

  - DFUControlReceived – ??就會自動呼叫本事件。

    - 參數：

      - dfu_control([?](https://appinventor.mit.edu/explore/ai2/support/blocks/listsU.html#makealist)) — 由裝置傳來的無號位元值(unsigned byte)清單。

![](/images/972056c065a9b75e.png)

- 

  - WroteDFUControl – ??就會自動呼叫本事件。

    - 參數：

      - dfu_control(?) — ??。

![](/images/90b736aa05415880.png)
