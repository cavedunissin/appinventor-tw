---
title: "在Windows 下架設 App Inventor 2 伺服器 (2013)"
---

# 在Windows 下架設 App Inventor 2 伺服器 (2013)

> **歷史文章提醒**：本文寫於 2013 年，介紹當年自行架設 App Inventor 2 伺服器的方式。現在一般學習直接使用 MIT 官方線上版即可，不需自行架設；本文內容僅供參考，軟體版本皆已過時。

| 在Windows架設AppInventor伺服器 |

作者：jerry73204@CAVE

日期：20131211

## 軟體需求

本文各軟體版號以括弧註解爲準

1. Oracle Java Development Kit（1.7.0 update 45）
2. Apache Ant（1.9.2）

   在Apache Ant官方網站的下載頁面（https://ant.apache.org/bindownload.cgi），點選Current Release of Ant章節下面的 `apache-ant-1.9.2-bin.zip` 文字下載檔案。

3. Git for Windows（1.8.4-preview20130916）

   Git一種版本控制工具，可用來協調多人程式專案的工作，有多個著名開源軟體專案使用Git管理開發工作，比如Linux核心專案。AppInventor專案也使用Git。編譯AppInventor的過程會用到Git。

   進入Git官方網站（https://git-scm.com/），右手邊有下載連結。

4. Google AppEngine SDK for Java（1.8.8）

   Google AppEngine是Google提供的網站平臺，目前提供Python、Java、Go三種程式語言的版本。AppInventor是基於Google AppEngine框架上開發。

   官方下載頁面（https://developers.google.com/appengine/downloads）的Google App Engine SDK for Java章節下面有連結。

5. AppInventor原始碼

   AppInventor在GitHub的專案頁面（https://github.com/mit-cml/appinventor-sources）右下有一個Download ZIP的下載連結。

各個檔案下載完成之後，呈現目錄列表如下。在開始建置AppInventor伺服之前，先安裝 `jdk-7u45-windows-i586.exe` 和 `Git-1.8.4-preview20130916.exe`，然後解壓 `appengine-java-sdk-1.8.8.zip` 和 `apache-ant-1.9.2-bin.zip` 到同目錄。

```
├── jdk-7u45-windows-i586.exe
├── Git-1.8.4-preview20130916.exe
├── apache-ant-1.9.2-bin.zip
├── appengine-java-sdk-1.8.8.zip
├── appinventor-sources-master/
```

另外開啓建置之前，必須把 `ant` 和 `javac` 程式的位置加到環境變數的 `PATH`。

## 建置

1. 編譯AppInventor伺服器

   1. 開啓Git Bash，切到 `appinventor-sources-master/appinventor` 目錄下面，當下目錄會看到 `build.xml` 檔案。
   2. 執行 `ant` 指令，開始編譯程式，過程可能要花10分鐘左右。
   3. 編譯完成後，如果看到 `BUILD SUCCESSFUL` 文字，表示編譯成功。

2. 執行AppInventor伺服器

   1. 續前步驟，在同目錄下用Git Bash執行以下指令，`<埠口>` 填入伺服器開啓服務的埠口，比如 `8888`；`<伺服器位置>` 是伺服器的位置，通常是一個IP，如果沒有指定特定IP，一般是填入 `0.0.0.0`。

      ```bash
      <AppEngine安裝目錄>/bin/dev_appserver.sh --port=<埠口> --address=<伺服器位置> appengine/build/war
      ```

      範例：

      ```bash
      /c/appengine-java-sdk-1.8.8/bin/dev_appserver.sh --port=8888 --address=0.0.0.0 appengine/build/war
      ```

3. 執行Build Server

   AppInventor伺服器提供打包程式下載到手機的服務，必須透過Build Server達成。也可以選擇不啓動Build Server，變成是AppInventor會缺少打包程式功能。若要啓動Build Server，續上步驟同個目錄，切換到當下目錄的 `buildserver`，執行

   ```bash
   ant RunLocalBuildServer
   ```
