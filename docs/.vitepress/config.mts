import { defineConfig } from 'vitepress'
import sidebar from './sidebar.json'

const SITE_URL = 'https://cavedunissin.github.io'
const BASE = '/appinventor-tw/'
const OG_IMAGE = `${SITE_URL}${BASE}images/appinventor-tw-banner.jpg`

export default defineConfig({
  lang: 'zh-TW',
  title: 'AppInventor 中文學習網',
  description: 'MIT App Inventor 2 中文教學、指令手冊與物聯網實作知識庫',
  base: BASE,
  ignoreDeadLinks: true,
  cleanUrls: true,
  // 舊站為純白單一外觀，不提供深色模式
  appearance: false,
  // 遷站後讓 Google 重新索引：建置時產生 sitemap.xml
  // hostname 需含 base 路徑，否則產出的網址會缺 /appinventor-tw/
  sitemap: {
    hostname: `${SITE_URL}${BASE}`
  },
  markdown: {
    attrs: {
      disable: true
    }
  },

  head: [
    ['link', { rel: 'icon', type: 'image/png', href: '/appinventor-tw/images/appinventor-tw-logo.png' }],
    ['meta', { name: 'theme-color', content: '#ffffff' }],
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:site_name', content: 'AppInventor 中文學習網' }],
    ['meta', { property: 'og:locale', content: 'zh_TW' }],
    ['meta', { property: 'og:image', content: OG_IMAGE }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ['meta', { name: 'twitter:image', content: OG_IMAGE }]
  ],

  // 每頁 canonical + OG/Twitter 標籤（標題、描述、網址）
  transformHead({ pageData }) {
    const path = pageData.relativePath
      .replace(/index\.md$/, '')
      .replace(/\.md$/, '/')
    const canonical = encodeURI(`${SITE_URL}${BASE}${path}`)
    const title = pageData.frontmatter.title || pageData.title || 'AppInventor 中文學習網'
    const description = pageData.frontmatter.description || pageData.description || 'MIT App Inventor 2 中文教學、指令手冊與物聯網實作知識庫'
    return [
      ['link', { rel: 'canonical', href: canonical }],
      ['meta', { property: 'og:title', content: title }],
      ['meta', { property: 'og:description', content: description }],
      ['meta', { property: 'og:url', content: canonical }],
      ['meta', { name: 'twitter:title', content: title }],
      ['meta', { name: 'twitter:description', content: description }]
    ]
  },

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

    // 依 git 紀錄顯示每篇文章最後更新日期
    lastUpdated: {
      text: '最後更新',
      formatOptions: {
        dateStyle: 'medium'
      }
    },

    returnToTopLabel: '回到頂部',
    sidebarMenuLabel: '文章目錄',

    socialLinks: [
      { icon: 'github', link: 'https://github.com/cavedunissin/appinventor-tw' }
    ],

    footer: {
      message: 'AppInventor 中文學習網（CAVEDU 教育團隊整理維護）',
      copyright: 'Copyright © 2026 CAVEDU 教育團隊'
    }
  }
})
