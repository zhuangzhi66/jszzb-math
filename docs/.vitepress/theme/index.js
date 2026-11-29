import DefaultTheme from 'vitepress/theme'
import Flashcards from './Flashcards.vue'
import 'katex/dist/katex.min.css'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('Flashcards', Flashcards)
  },
}
