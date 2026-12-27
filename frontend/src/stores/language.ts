import { defineStore } from 'pinia'
import type { Locale } from '../config/translations'

const nextLocale: Record<Locale, Locale> = {
    ru: 'en',
    en: 'uk',
    uk: 'ru',
}

interface LanguageState {
    locale: Locale
}

export const useLanguageStore = defineStore('language', {
    state: (): LanguageState => ({
        locale: 'ru',
    }),

    actions: {
        cycleLocale() {
            this.locale = nextLocale[this.locale]
        },
    },
})
