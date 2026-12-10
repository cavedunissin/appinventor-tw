import { defineConfig } from 'vitepress'
import sidebar from './sidebar.json'

export default defineConfig({
  lang: 'zh-TW',
  title: 'AppInventor 中文學習網',
  description: 'MIT App Inventor 2 中文教學、指令手冊與物聯網實作知識庫',
  base: '/appinventor-tw/',
  ignoreDeadLinks: true,
  cleanUrls: true,
  markdown: {
    attrs: {
      disable: true
    }
  },

  head: [
    ['link', { rel: 'icon', type: 'image/png', href: '/appinventor-tw/images/appinventor-tw-logo.png' }],
    ['meta', { name: 'theme-color', content: '#7cb518' }]
  ],

  themeConfig: {
    logo: '/images/appinventor-tw-logo.png',
    siteTitle: 'AppInventor 中文學習網',

    nav: [
      { text: '首頁', link: '/' },
      { text: '認識與建置', link: '/getting-started/' },
      { text: 'AI2 指令中文化', link: '/components/' },
      { text: '物聯網與開發板', link: '/iot-hardware/' },
      { text: '機器人專區', link: '/robotics/' },
      { text: 'AI 與視覺辨識', link: '/ai-vision/' },
      { text: '地圖與資料', link: '/maps-data/' },
      { text: '專題教學', link: '/tutorials/' },
      { text: '課程與認證', link: '/courses-events/' }
    ],

    sidebar,

    search: {
      provider: 'local',
      options: {
        translations: {
          button: {
            buttonText: '搜尋教學與元件',
            buttonAriaLabel: '搜尋教學與元件'
          },
          modal: {
            noResultsText: '找不到相關結果',
            resetButtonTitle: '清除搜尋',
            footer: {
              selectText: '選擇',
              navigateText: '切換',
              closeText: '關閉'
            }
          }
        }
      }
    },

    outline: {
      label: '本頁目錄',
      level: [2, 3]
    },

    docFooter: {
      prev: '上一篇',
      next: '下一篇'
    },

    returnToTopLabel: '回到頂部',
    sidebarMenuLabel: '文章目錄',
    darkModeSwitchLabel: '深色模式',

    socialLinks: [
      { icon: 'github', link: 'https://github.com/cavedunissin/appinventor-tw' }
    ],

    footer: {
      message: 'AppInventor 中文學習網（CAVEDU 教育團隊整理維護）',
      copyright: '由原 Google 協作平台遷移至 VitePress 重建'
    }
  }
})
