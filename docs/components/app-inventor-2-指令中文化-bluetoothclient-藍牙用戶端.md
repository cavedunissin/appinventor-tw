---
title: "App Inventor 2 指令中文化 BluetoothClient 藍牙用戶端"
---

# App Inventor 2 指令中文化 BluetoothClient 藍牙用戶端

`BluetoothClient` 藍牙用戶端

藍牙用戶端元件。

屬性

Secure

是否使用SSP（簡易安全配對），支援藍牙v2.1或更高版本的設備。當與嵌入式藍牙設備工作時，此屬性可能需要設置為False。(`Android2`.0-2.2，此屬性設置將被忽略)。

`BluetoothClient.Secure` : 是否使用SSP

Disconnect

`BluetoothClient.Disconnect`：中斷藍牙連線。

![](/images/50bab6b8dfd5df81.png)

IsDevicePaired(text address)

`BluetoothClient.IsDevicePaired`：檢查指定位址的藍牙裝置是否已配對。

![](/images/2a13b145da967842.png)

![](/images/e1ec933483360949.png)

ReceiveSigned1ByteNumber

`BluetoothClient.ReceiveSigned1ByteNumber`：從所連接的藍牙裝置接收1位元組長度的有正負號數值( 以下簡稱有號數)。

AddressesAndNames

已配對藍牙裝置的名稱 / 位址清單。請注意如果您的手機從未和任何裝置進行藍牙配對，則本清單將為空。

`BluetoothClient.AddressesAndNames` : 取得已配對藍牙裝置的名稱 / 位址清單。

![](/images/dece822c01d2fa3d.png)

![](/images/919d3a4934537dbe.png)

ReceiveSigned2ByteNumber()

`BluetoothClient.ReceiveSigned2ByteNumber`：從所連接的藍牙裝置接收2位元組長度的有號數。

Available

回傳當下的Android裝置上是否可使用藍牙。

`BluetoothClient.Available` : 取得當下的Android裝置上是否可使用藍牙。

![](/images/bfa5a8d3828f4407.png)

ReceiveSigned4ByteNumber()

`BluetoothClient.ReceiveSigned4ByteNumber`：從所連接的藍牙裝置接收4 位元組長度的有號數。

![](/images/74721060ed32e3f2.png)

![](/images/cfa37ea4b0658926.png)

CharacterEncoding 

收發訊息時的字元編碼。

`BluetoothClient.CharacterEncoding`：取得收發訊息時的字元編碼。

Set `BluetoothClient.CharacterEncoding`：設定收發訊息時的字元編碼。

ReceiveSignedBytes(number `numberOfBytes`) 

`BluetoothClient.ReceiveSignedBytes`：從所連接的藍牙裝置接收多個有號位元組值。如果`numberOfBytes`小於 0，將持續讀取直到收到一個界定字元為止。

![](/images/43a5ddf1a83c5567.png)

![](/images/0015b65e74b72f24.png)

DelimiterByte 

呼叫 ReceiveText、ReceiveSignedBytes、ReceiveUnsignedBytes 等函數時，當引數`numberOfBytes`為負值，須使用界定字元(Delimiter Byte)當資料串結尾。 

`BluetoothClient.DelimiterByte`：取得界定字元。

Set `BluetoothClient.DelimiterByte`：設定界定字元。

ReceiveText(number `numberOfBytes`)

`BluetoothClient.ReceiveText`：從所連接的藍牙裝置接收一個字串。如果 `numberOfBytes` 小於 0，將持續讀取直到收到一個界定字元為止。 

從所連接的藍牙裝置接收一個字串。如果 `numberOfBytes` 小於 0，將持續讀取直到收到一個delimiter byte value為止。

![](/images/237d90ebcccdb5d5.png)

![](/images/8629655a179e7c8e.png)

ReceiveUnsigned1ByteNumber()

`BluetoothClient.ReceiveUnsigned1ByteNumber`：從所連接的藍牙裝置接收1位元組長度的無號數。

Enabled 

本項需設為真，才能使用藍牙。

`BluetoothClient.Enabled`：取得藍牙用戶端現在是否可使用(boolean)

![](/images/6fe15ffaf9d49fdf.png)

![](/images/98ad57d4cae768a3.png)

ReceiveUnsigned2ByteNumber()

`BluetoothClient.ReceiveUnsigned2ByteNumber`：從所連接的藍牙裝置接收2位元組長度的無號數。

HighByteFirst

2 及 4 位元組數值是否應先從最高位元開始傳送，確認通訊裝置的文件說明，應能與 App適當通訊，Big-endian俗稱為高位元組資料優先的排序方式。 

`BluetoothClient.HighByteFirst`：取得高位元組資料優先的排序方式。 

Set `BluetoothClient.HighByteFirst`：設定高位元組資料優先的排序方式。 

![](/images/e7fe08e177e84231.png)

ReceiveUnsigned4ByteNumber()

`BluetoothClient.ReceiveUnsigned4ByteNumber`：從所連接的藍牙裝置接收4位元組長度的無號數。

![](/images/17ee5de3023966b4.png)

![](/images/3989bd8d8522691d.png)

IsConnected

是否已建立藍牙連線。

`BluetoothClient.IsConnected`：取得是否已建立藍牙連線。

ReceiveUnsignedBytes(number `numberOfBytes`) 

`BluetoothClient.ReceiveUnsignedBytes`：從所連接的藍牙裝置接收多個無號位元組值。如果`numberOfBytes`小於 0，將持續讀取直到收到一個界定字元為止。

![](/images/de65f2f6bf66f8e1.png)

![](/images/120fe7ca75dd5d90.png)

Send1ByteNumber(text number) 

`BluetoothClient.Send1ByteNumber` : 對已連接的藍牙裝置發送1位元組長度的數字。

方法

BytesAvailableToReceive

`BluetoothClient.BytesAvailableToReceive`：回傳在不塞車情況下的可接收位元組數（估計值）。

![](/images/b155c37373097301.png)

Send2ByteNumber(text number) 

`BluetoothClient.Send2ByteNumber` : 對已連接的藍牙裝置發送2位元組長度的數字。

![](/images/b5ceed21c9242f7a.png)

![](/images/05a37eb4ab03a842.png)

Connect(text address) 

`BluetoothClient.Connect`：與指定位址與序列埠的藍牙裝置進行連線，如果連接成功，則回傳 true。 address 參數中可在MAC位址後包含額外的字元。

這代表您可以在不拆開address與name的情況之下，從AddressesAndNames 屬性所回傳的清單中載送一些資料出去。

Send4ByteNumber(text number) 

`BluetoothClient.Send4ByteNumber` : 對已連接的藍牙裝置發送4位元組長度的數字。

![](/images/692fab21dfdd523e.png)

![](/images/8339474570b631c4.png)

SendBytes(list list) 

`BluetoothClient.SendBytes` : 對已連接的藍牙裝置發送位元組清單，即byte array。

ConnectWithUUID(text address, text uuid) 

`BluetoothClient.ConnectWithUUID`：和指定位址及UUID（Universally Unique Identiﬁer，通用唯一識別碼）的藍牙裝置進行連線。如果連接成功，則回傳 true。address參數中可在MAC位址後包含額外的字元。

這代表您可以在不拆開address與name 的情況之下，從AddressesAndNames 屬性所回傳的清單中載送一些資料出去。

樂高NXT 機器人的UUID 皆為00001101-0000-1000-8000-00805F9B34FB。

![](/images/1a995058ba346459.png)

SendText(text text) 

`BluetoothClient.SendText` : 對已連接的藍牙裝置發送字串。

![](/images/af6db1ab23529c40.png)

![](/images/7b1f90cf33d5630c.png)
