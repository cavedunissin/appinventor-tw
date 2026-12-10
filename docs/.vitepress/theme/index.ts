import { h } from 'vue'
import DefaultTheme from 'vitepress/theme'
import { withBase } from 'vitepress'
import './custom.css'

export default {
  extends: DefaultTheme,
  Layout() {
    return h(DefaultTheme.Layout, null, {
      'home-hero-before': () =>
        h('div', { class: 'app-tw-banner-bar' }, [
          h('img', {
            src: withBase('/images/appinventor-tw-banner.jpg'),
            alt: 'App Inventor TW 中文學習網 — CAVEDU 教育團隊'
          })
        ])
    })
  }
}
