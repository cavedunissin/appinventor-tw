---
title: "App Inventor 2 指令中文化 時鐘 Clock元件"
---

# App Inventor 2 指令中文化 時鐘 Clock元件

Clock 時鐘

Component `Clock1`

`Clock`元件可產生一個計時器，定期發起某個事件。它也可進行各種時間單位的運算與換算。

`Clock`元件的主要用途之一就是計時器（timer）。設定時間區件之後，計時器就會定期觸發，因而呼叫timer事件。

`Clock`元件的第二個用途是進行時間的各種運算，並以不同單位來表達時間。`Clock`元件所使用的內部不時間格式稱為instant。`Clock`元件的`Now`方法可以將現在的時間以instant來回傳。`Clock`元件提供了許多方法來操作instant，例如回傳一個短短數秒鐘或長達數月數年的instant。此外它還提供了多種時間顯示方法，以指定instant的方式來顯示秒、分鐘、 小時、 天。

屬性

TimerInterval

時間區間，單位為毫秒。

Set `Clock1.TimerInterval` : 設定 `Clock` 的時間區間

`Clock1.TimerInterval` : 取得 `Clock` 的時間區間

`AddDays`(instant, Number days) 

Call `Colck1.AddDays` : 在指定instant後加上指定的天數。

![](/images/7c30136c52af70ae.png)

AddWeeks(instant, Number weeks) 

Call `Clock1.AddWeeks` : 在指定instant後加上指定的周數。

![](/images/cb628a18c4a81191.png)

AddMonths(instant, Number months) 

Call `Clock1.AddMonths` : 在指定instant後加上指定的月數。

![](/images/5b05ff1257a699b2.png)

![](/images/e0e953c2d7a93ad4.png)

AddYears(instant, Number years) 

Call `Clock1.AddYears` : 在指定instant後加上指定的年數。

TimerEnabled

本項需設定為真，才可觸發計時器。

Set `Clock1.TimerEnabled` : 設定 `Clock` 為可/不可使用 

`Clock1.TimerEnabled` :  取得 Clock 現在是否可使用(boolean)

![](/images/90e901f5bf727871.png)

`Duration`(Calendar start, Calendar end) 

Call `Clock1.Duration` : 取得兩個instant之間的時間差，單位為毫秒。

![](/images/4ff283453abe1a36.png)

![](/images/b7da66fd45955bbc.png)

TimerAlwaysFires

本項如果是真的，即便App Inventor程式沒在螢幕前端，計時器將是會繼續觸發。

Set `Clock1.TimerAlwaysFires` : 設定 `Clock` 是否永遠觸發

`Clock1.TimerAlwaysFires` : 取得 Clock 現在是否永遠觸發(boolean)

Second(Calendar instant) 

Call `Clock1.Second` : 取得一分鐘之內的秒數。

![](/images/18d76a55a4299416.png)

![](/images/7c5418d71d2c6258.png)

`Minute`(Calendar instant) 

Call `Clock1.Minute` : 取得一小時之內的分鐘數。

事件

Timer()

When `Clock1.Timer` : 當定時器停止作動時呼叫本事件。

![](/images/f1c87964ff1d602f.png)

`Hour`(Calendar instant) 

Call `Clock1.Hour` : 取得一天中的小時數。

![](/images/48121c41c4da071a.png)

![](/images/c4f99aa0fdb124fb.png)

DayOfMonth(Calendar instant) 

Call `Clock1.DayOfMonth` : 取得一個月中的某一天，由1~31之間的數字所代表。

方法

`SystemTime`()

Call `Clock1.Time` : Android裝置的內部系統時間，單位為毫秒。 

![](/images/6eb3f0de74f0874c.png)

![](/images/98b990535296c18f.png)

Weekday(Calendar instant) 

Call `Clock1.Weekday` : 取得一周中的某一天，由1~7之間的數來字代表星期一~星期日。

`Now`()

Call `Clock1.Now` : 從Android裝置的clock所讀取的當下現在時間。 

![](/images/f6e337afab19a9dc.png)

![](/images/4b3911d75a965fa7.png)

WeekdayName(Calendar instant) 

Call `Clock1.WeekdayName` : 回傳今天是星期幾。

`MakeInstant`(Text from)

Call `Clock1.MakeInstant` : 以「MM/DD/YYYY hh:mm:ss」、「MM/DD/YYYY」或「hh:mm」等時間格式來產生一個instant。 

![](/images/9b17e49e9b79cf39.png)

![](/images/63aa0c758f53b53b.png)

`Month`(Calendar instant) 

Call `Clock1.Month` : 取得一個月中的某個月，由1~12之間的數來字代表1~12月。

MakeInstantFromMillis(Number millis)

Call `Clock1.MakeinstantFromMillis` : 以指定毫秒數來產生一個instant。

![](/images/483afd89149a1b83.png)

![](/images/85d810788dcc77dc.png)

MonthName(Calendar instant) 

Call `Clock1.MonthName` : 回傳現在是幾月。

GetMillis(instant)

Call `Clock1.GetMillis` : 從1970年1月1日0:00開始累計的時間，單位為毫秒。

![](/images/fd83e67a4b439b9d.png)

![](/images/3a79ed39031a82a1.png)

`Year`(Calendar instant) 

Call `Clock1.Year` : 回傳現在是西元第幾年。

`AddSeconds`(instant, Number seconds)

Call `Clock1.AddSeconds` : 在指定instant後加上指定的秒數。

![](/images/aef02f6850cf7771.png)

![](/images/1972f35f5807cde9.png)

`FormatDateTime`(Calendar instant) 

Call `Clock1.FormatDateTime` : 回傳一字串代表某instant的時間日期格式。

`AddMinutes`(instant, Number minutes)

Call `Clock1.AddMinutes` : 在指定instant後加上指定的分鐘數。

![](/images/c170642d73c5d9c6.png)

![](/images/5c02abd971f8dc1a.png)

`FormatDate`(Calendar instant) 

Call `Clock1.FormatDate` : 回傳一字串代表某instant的日期格式。

![](/images/d22cc920d263bfa2.png)

`AddHours`(instant, Number hours)

Call `Clock1.AddHours` : 在指定instant後加上指定的小時數。

`FormatTime`(Calendar instant) 

Call `Clock1.FormatTime` : 回傳一字串代表某instant的時間格式。

![](/images/9bfdd294ae80de3f.png)

![](/images/c0150261d09e64f2.png)
