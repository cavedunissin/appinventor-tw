---
title: "App Inventor 2 指令中文化 Sound 聲音"
---

# App Inventor 2 指令中文化 Sound 聲音

Sound 聲音

Sound 元件可用來播放較短的音效檔，或使裝置震動。

Sound 為一非可視元件，它可用來播放音效檔和讓手機震動（單位為毫秒）。要播放的音效檔檔名可在 Deisgner 或 Block Editor 中設定。

請參考 http://developer.android.com/guide/appendix/media-formats.html 來參考有關檔案類型的詳細資訊。

Sound 元件適用於播放較短的聲音檔，如果要播放較長的聲音檔例如一首歌，這時請使用Player 元件。

屬性

Source

指定要播放的音效檔。

Sound.Sourse : 取得 Sound 播放的聲音檔

Set Sound.Sourse : 設定 Sound 播放的聲音檔

方法

Pause

Sound.Pause : 暫停播放音效檔

!

Play

Sound.Play : 開始播放音效檔。

!

Resume 

回復先前狀態。

Sound.Resume : 重新播放已暫停之音效檔。

!

!

Stop 

Sound.Stop : 停止播放音效檔。

MinimumInterval

播放時間長度，單位為毫秒。

Sound.Sourse : 取得 Sound 播放的時間長度

Set Sound.Sourse : 設定 Sound 播放的時間長度

!

Vibrate(number millisecs) 

Sound.Vibrate : 使手機震動，需指定震動時間，單位為毫秒。

!

!
