<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import logoUrl from '../../pablic/SE.png'
import englishFlagUrl from '../../pablic/flags/en.svg'
import ukrainianFlagUrl from '../../pablic/flags/ua.svg'
import russianFlagUrl from '../../pablic/flags/ru.svg'
import { translations, type Locale } from '../config/translations'
import { useAuthStore } from '../stores/auth'
import { useCartStore } from '../stores/cart'
import { useLanguageStore } from '../stores/language'

const emit = defineEmits<{
    openAuth: []
    openCart: []
}>()

const router = useRouter()
const authStore = useAuthStore()
const cartStore = useCartStore()
const languageStore = useLanguageStore()

const languages: Record<Locale, { code: string; flag: string; name: string }> = {
    en: { code: 'EN', flag: englishFlagUrl, name: 'English' },
    uk: { code: 'UK', flag: ukrainianFlagUrl, name: 'Українська' },
    ru: { code: 'RU', flag: russianFlagUrl, name: 'Русский' },
}
const messages = computed(() => translations[languageStore.locale])
const currentLanguage = computed(() => languages[languageStore.locale])
const languageButtonLabel = computed(
    () => `${messages.value.header.language}: ${currentLanguage.value.name}. ${messages.value.header.changeLanguage}`,
)
const searchQuery = ref('')
const isMobileMenuOpen = ref(false)

const cycleLanguage = () => {
    languageStore.cycleLocale()
}

const submitSearch = async () => {
    const query = searchQuery.value.trim()
    if (!query) return

    isMobileMenuOpen.value = false
    await router.push({ name: 'catalog', query: { search: query } })
}
</script>

<template>
    <header class="site-header">
        <div class="site-header__top">
            <RouterLink class="site-header__brand" to="/" :aria-label="messages.header.homeLinkAria">
                <img class="site-header__logo" :src="logoUrl" :alt="messages.header.logoAlt">
                <span class="site-header__brand-name">
                    <span class="site-header__smart">Smart</span>
                    <span class="site-header__electric">Electric</span>
                </span>
            </RouterLink>

            <form class="site-header__search" role="search" @submit.prevent="submitSearch">
                <label class="site-header__visually-hidden" for="site-search">{{ messages.header.searchProducts }}</label>
                <input id="site-search" v-model="searchQuery" type="search" :placeholder="messages.header.searchProducts" autocomplete="off">
                <button class="site-header__search-submit" type="submit" :aria-label="messages.header.find"
                    :data-tooltip="messages.header.find">
                    <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.8" cy="10.8" r="6.4" /><path d="m16 16 4.2 4.2" /></svg>
                </button>
            </form>

            <div class="site-header__actions">
                <button class="site-header__action site-header__account" type="button"
                    :aria-label="messages.header.account" :data-tooltip="messages.header.account" @click="emit('openAuth')">
                    <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="3.5" /><path d="M4.8 20c.7-3.2 3.4-5.1 7.2-5.1s6.5 1.9 7.2 5.1" /></svg>
                    <span>{{ authStore.isAuthenticated ? authStore.user?.username : messages.header.account }}</span>
                </button>

                <span class="site-header__action site-header__favorite" role="img"
                    :aria-label="messages.header.favorites" :data-tooltip="messages.header.favorites">
                    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.4 5.8a5 5 0 0 0-7.1 0L12 7.1l-1.3-1.3a5 5 0 0 0-7.1 7.1L12 21l8.4-8.1a5 5 0 0 0 0-7.1Z" /></svg>
                    <span>{{ messages.header.favorites }}</span>
                </span>

                <button class="site-header__action site-header__cart" type="button"
                    :aria-label="messages.header.cart" :data-tooltip="messages.header.cart" @click="emit('openCart')">
                    <span class="site-header__icon-wrap">
                        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 4h2l2.2 11.1a2 2 0 0 0 2 1.6h7.9a2 2 0 0 0 2-1.6L21 8H6" /><circle cx="10" cy="20" r="1" /><circle cx="18" cy="20" r="1" /></svg>
                        <span v-if="cartStore.cart" class="site-header__cart-count">{{ cartStore.itemsCount }}</span>
                    </span>
                    <span>{{ messages.header.cart }}</span>
                </button>

                <button class="site-header__language" type="button"
                    :aria-label="languageButtonLabel"
                    :data-tooltip="currentLanguage.name" @click="cycleLanguage">
                    <img :src="currentLanguage.flag" :alt="currentLanguage.name">
                    <span>{{ currentLanguage.code }}</span>
                </button>

                <button class="site-header__menu-toggle" type="button" :aria-expanded="isMobileMenuOpen"
                    aria-controls="site-navigation"
                    :aria-label="isMobileMenuOpen ? messages.header.closeMenu : messages.header.openMenu"
                    :data-tooltip="isMobileMenuOpen ? messages.header.closeMenu : messages.header.openMenu"
                    @click="isMobileMenuOpen = !isMobileMenuOpen">
                    <svg viewBox="0 0 24 24" aria-hidden="true"><path v-if="!isMobileMenuOpen" d="M4 6h16M4 12h16M4 18h16" /><path v-else d="m6 6 12 12M18 6 6 18" /></svg>
                    <span>{{ messages.header.menu }}</span>
                </button>
            </div>
        </div>

        <nav id="site-navigation" class="site-header__navigation"
            :class="{ 'site-header__navigation--open': isMobileMenuOpen }"
            :aria-label="messages.header.primaryNavigation">
            <RouterLink to="/" @click="isMobileMenuOpen = false">{{ messages.navigation.home }}</RouterLink>
            <RouterLink to="/catalog" @click="isMobileMenuOpen = false">{{ messages.navigation.catalog }}</RouterLink>
        </nav>
    </header>
</template>

<style scoped>
.site-header {
    --surface: #1769aa;
    --surface-raised: #515862;
    --ink: #f3f5f7;
    --blue: #1769aa;
    color: var(--ink);
    padding: .8rem clamp(1rem, 3vw, 2.75rem) .65rem;
    background: var(--surface);
    border-radius: 0 0 1.5rem 1.5rem;
    box-shadow: 8px 8px 18px #24282d, -8px -8px 18px #4c535c;
}

.site-header__top {
    display: grid;
    grid-template-columns: auto minmax(12rem, 1fr) auto;
    align-items: center;
    gap: clamp(1rem, 2vw, 2rem);
}

.site-header__brand {
    display: inline-flex;
    align-items: center;
    gap: .7rem;
    color: inherit;
    text-decoration: none;
    white-space: nowrap;
}

.site-header__logo {
    display: block;
    width: clamp(2.6rem, 3.8vw, 3.5rem);
    height: clamp(2.6rem, 3.8vw, 3.5rem);
    object-fit: contain;
}

.site-header__brand-name {
    display: grid;
    font-size: clamp(1rem, 1.5vw, 1.35rem);
    font-style: italic;
    font-weight: 750;
    line-height: 1.05;
}

.site-header__smart { color: #75bdf0; }
.site-header__electric { color: #f0b900; }

.site-header__search {
    display: flex;
    min-width: 0;
    width: 100%;
    max-width: 34rem;
    justify-self: center;
    align-items: center;
    padding: .15rem .25rem .15rem .7rem;
    border-radius: 999px;
    background: #e9eef5;
    box-shadow: inset 4px 4px 8px #c8cfd7, inset -4px -4px 8px #fff;
}

.site-header__search input {
    width: 100%;
    min-width: 0;
    padding: .48rem .35rem;
    color: #25364b;
    font: inherit;
    border: 0;
    outline: 0;
    background: transparent;
}

.site-header__search input::placeholder { color: #66768a; }

.site-header__search-submit,
.site-header__language,
.site-header__menu-toggle {
    position: relative;
    display: inline-flex;
    width: 2.1rem;
    height: 2.1rem;
    flex: 0 0 auto;
    align-items: center;
    justify-content: center;
    padding: 0;
    color: #25364b;
    font: inherit;
    font-weight: 700;
    border: 0;
    border-radius: .7rem;
    cursor: pointer;
    background: #e9eef5;
    box-shadow: 4px 4px 8px #2d3238, -3px -3px 7px #626a74;
    transition: color 140ms ease, transform 140ms ease, box-shadow 140ms ease;
}

.site-header__search-submit {
    width: 1.85rem;
    height: 1.85rem;
    color: #25364b;
    border-radius: 50%;
    background: #e9eef5;
}

.site-header__actions {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: clamp(.45rem, 1vw, .8rem);
}

.site-header__action {
    position: relative;
    display: inline-grid;
    width: 2.1rem;
    height: 2.1rem;
    flex: 0 0 auto;
    place-items: center;
    padding: 0;
    color: #25364b;
    font: inherit;
    text-align: center;
    text-decoration: none;
    border: 0;
    border-radius: .7rem;
    background: #e9eef5;
    box-shadow: 4px 4px 8px #2d3238, -3px -3px 7px #626a74;
    transition: color 140ms ease, transform 140ms ease, box-shadow 140ms ease;
}

button.site-header__action { cursor: pointer; }

.site-header__action > span:not(.site-header__icon-wrap) {
    position: absolute;
    width: 1px;
    height: 1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    clip-path: inset(50%);
}

.site-header__action:hover,
.site-header__language:hover,
.site-header__menu-toggle:hover {
    color: #1769aa;
    transform: translateY(-1px);
    box-shadow: 6px 6px 10px #2d3238, -4px -4px 8px #626a74;
}

.site-header__search-submit:hover {
    color: #1769aa;
    box-shadow: 6px 6px 10px #2d3238, -4px -4px 8px #626a74;
}

.site-header__action svg,
.site-header__search-submit svg,
.site-header__menu-toggle svg {
    width: 1.25rem;
    height: 1.25rem;
    fill: none;
    stroke: currentColor;
    stroke-width: 1.7;
    stroke-linecap: round;
    stroke-linejoin: round;
}

.site-header__icon-wrap { position: relative; }

.site-header__cart-count {
    position: absolute;
    top: -.45rem;
    right: -.65rem;
    min-width: 1.2rem;
    padding: .08rem .25rem;
    color: #fff;
    font-size: .68rem;
    line-height: 1.2;
    border-radius: 999px;
    background: var(--blue);
}

.site-header__language img {
    width: 1.35rem;
    height: .95rem;
    object-fit: cover;
}

.site-header__language span,
.site-header__menu-toggle span {
    position: absolute;
    width: 1px;
    height: 1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    clip-path: inset(50%);
}

.site-header [data-tooltip]::after {
    position: absolute;
    z-index: 10;
    top: calc(100% + .45rem);
    left: 50%;
    padding: .45rem .65rem;
    color: #fff;
    font-size: .75rem;
    font-weight: 600;
    line-height: 1.2;
    white-space: nowrap;
    border-radius: .4rem;
    background: #25292e;
    box-shadow: 0 4px 10px rgb(0 0 0 / 24%);
    content: attr(data-tooltip);
    opacity: 0;
    pointer-events: none;
    transform: translate(-50%, -.2rem);
    transition: opacity 120ms ease, transform 120ms ease;
}

.site-header [data-tooltip]:hover::after,
.site-header [data-tooltip]:focus-visible::after {
    opacity: 1;
    transform: translate(-50%, 0);
}

.site-header [data-tooltip]:focus-visible {
    outline: 3px solid #f0b900;
    outline-offset: 3px;
}

.site-header__navigation {
    display: none;
    gap: .75rem;
    margin-top: 1rem;
    padding-top: .85rem;
    border-top: 1px solid rgb(255 255 255 / 18%);
}

.site-header__navigation a {
    padding: .55rem 1rem;
    color: inherit;
    font-weight: 650;
    text-decoration: none;
    border-radius: .75rem;
}

.site-header__navigation a:hover,
.site-header__navigation a.router-link-active {
    color: #f0b900;
    box-shadow: inset 3px 3px 6px #25292e, inset -3px -3px 6px #4d545d;
}

.site-header__menu-toggle { display: none; }

.site-header__visually-hidden {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border: 0;
}

@media (max-width: 767px) {
    .site-header {
        padding: .55rem 1rem .7rem;
        border-radius: 0 0 1.15rem 1.15rem;
    }

    .site-header__top {
        grid-template-columns: 1fr auto;
        gap: .65rem .85rem;
    }

    .site-header__brand { grid-column: 1; grid-row: 1; }
    .site-header__logo { width: 2.4rem; height: 2.4rem; }
    .site-header__brand-name { font-size: 1rem; }
    .site-header__search { grid-column: 1 / -1; grid-row: 2; width: 100%; max-width: none; box-sizing: border-box; }
    .site-header__actions { grid-column: 2; grid-row: 1; gap: .4rem; }
    .site-header__account, .site-header__favorite, .site-header__cart { display: none; }
    .site-header__language, .site-header__menu-toggle { width: 2rem; height: 2rem; }
    .site-header__menu-toggle { display: inline-flex; }
    .site-header__navigation {
        display: none;
        flex-direction: column;
        gap: .3rem;
        margin-top: .9rem;
        padding: .75rem;
        border: 0;
        border-radius: 1rem;
        background: var(--surface-raised);
        box-shadow: inset 4px 4px 8px #25292e, inset -4px -4px 8px #4d545d;
    }
    .site-header__navigation--open { display: flex; }
}

@media (min-width: 768px) and (max-width: 1100px) {
    .site-header__top { grid-template-columns: auto minmax(10rem, 1fr) auto; gap: .8rem; }
    .site-header__action { width: 2rem; height: 2rem; }
    .site-header__actions { gap: .4rem; }
}

@media (prefers-reduced-motion: reduce) {
    .site-header__action,
    .site-header__search-submit,
    .site-header__language,
    .site-header__menu-toggle,
    .site-header [data-tooltip]::after {
        transition: none;
    }
}
</style>
