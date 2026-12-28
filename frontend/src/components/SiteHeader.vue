<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import logoUrl from '../../pablic/SE.png'
import englishFlagUrl from '../../pablic/flags/en.svg'
import ukrainianFlagUrl from '../../pablic/flags/ua.svg'
import russianFlagUrl from '../../pablic/flags/ru.svg'
import MainNavigation from './MainNavigation.vue'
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
    <header
        class="rounded-b-3xl bg-[#1769aa] px-4 pb-[0.4rem] pt-[0.45rem] text-[#f3f5f7] shadow-[8px_8px_18px_#24282d,-8px_-8px_18px_#4c535c] max-[767px]:rounded-b-[1.15rem] max-[767px]:px-4 max-[767px]:pb-[0.45rem] max-[767px]:pt-[0.35rem] md:px-[clamp(1rem,3vw,2.75rem)]"
    >
        <div class="grid grid-cols-[auto_minmax(12rem,1fr)_auto] items-center gap-[clamp(0.65rem,1.4vw,1.25rem)] max-[767px]:grid-cols-[1fr_auto] max-[767px]:gap-x-[0.85rem] max-[767px]:gap-y-[0.4rem] min-[768px]:max-[1100px]:gap-[0.8rem]">
            <RouterLink
                class="col-[1] row-[1] inline-flex items-center gap-[0.55rem] whitespace-nowrap text-inherit no-underline"
                to="/"
                :aria-label="messages.header.homeLinkAria"
            >
                <img
                    class="block h-[clamp(2.2rem,3.2vw,2.9rem)] w-[clamp(2.2rem,3.2vw,2.9rem)] object-contain max-[767px]:h-[2.05rem] max-[767px]:w-[2.05rem]"
                    :src="logoUrl"
                    :alt="messages.header.logoAlt"
                >
                <span class="grid text-[clamp(1rem,1.5vw,1.35rem)] font-[750] italic leading-[1.05] max-[767px]:text-base">
                    <span class="text-[#75bdf0]">Smart</span>
                    <span class="text-[#f0b900]">Electric</span>
                </span>
            </RouterLink>

            <form
                class="relative box-border flex h-[33.6px] w-full min-w-0 max-w-[34rem] items-center justify-self-center rounded-full bg-[#e9eef5] py-0 pl-[0.7rem] pr-[0.25rem] shadow-[inset_4px_4px_8px_#c8cfd7,inset_-4px_-4px_8px_#fff] max-[767px]:col-span-2 max-[767px]:col-start-1 max-[767px]:row-start-2 max-[767px]:box-border max-[767px]:max-w-none"
                role="search"
                @submit.prevent="submitSearch"
            >
                <label class="sr-only" for="site-search">{{ messages.header.searchProducts }}</label>
                <input
                    id="site-search"
                    v-model="searchQuery"
                    class="h-full w-full min-w-0 border-0 bg-transparent px-[0.35rem] py-0 font-inherit text-[#25364b] outline-none placeholder:text-[#66768a] focus-visible:outline-none"
                    type="search"
                    :placeholder="messages.header.searchProducts"
                    autocomplete="off"
                >
                <button
                    class="site-header-tooltip relative inline-flex h-[33.6px] w-[33.6px] shrink-0 items-center justify-center rounded-full border-0 bg-[#e9eef5] p-0 text-[#25364b] shadow-[4px_4px_8px_#2d3238,-3px_-3px_7px_#626a74] transition-[color,transform,box-shadow] duration-[140ms] hover:-translate-y-px hover:text-[#1769aa] hover:shadow-[6px_6px_10px_#2d3238,-4px_-4px_8px_#626a74] focus-visible:outline focus-visible:outline-[3px] focus-visible:outline-offset-[3px] focus-visible:outline-[#f0b900]"
                    type="submit"
                    :aria-label="messages.header.find"
                    :data-tooltip="messages.header.find"
                >
                    <svg class="h-5 w-5 fill-none stroke-current stroke-[1.7] [stroke-linecap:round] [stroke-linejoin:round]" viewBox="0 0 24 24" aria-hidden="true">
                        <circle cx="10.8" cy="10.8" r="6.4" />
                        <path d="m16 16 4.2 4.2" />
                    </svg>
                </button>
            </form>

            <div class="col-[3] row-[1] flex items-center justify-end gap-[clamp(0.45rem,1vw,0.8rem)] max-[767px]:col-[2] max-[767px]:row-[1] max-[767px]:gap-[0.4rem] min-[768px]:max-[1100px]:gap-[0.4rem]">
                <RouterLink
                    class="site-header-tooltip relative inline-grid h-[33.6px] w-[33.6px] shrink-0 place-items-center rounded-[0.7rem] bg-[#e9eef5] p-0 text-center text-[#25364b] no-underline shadow-[4px_4px_8px_#2d3238,-3px_-3px_7px_#626a74] transition-[color,transform,box-shadow] duration-[140ms] hover:-translate-y-px hover:text-[#1769aa] hover:shadow-[6px_6px_10px_#2d3238,-4px_-4px_8px_#626a74] focus-visible:outline focus-visible:outline-[3px] focus-visible:outline-offset-[3px] focus-visible:outline-[#f0b900]"
                    to="/"
                    :aria-label="messages.navigation.home"
                    :data-tooltip="messages.navigation.home"
                >
                    <svg class="h-5 w-5 fill-none stroke-current stroke-[1.7] [stroke-linecap:round] [stroke-linejoin:round]" viewBox="0 0 24 24" aria-hidden="true">
                        <path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z" />
                    </svg>
                    <span class="sr-only">{{ messages.navigation.home }}</span>
                </RouterLink>

                <button
                    class="site-header-tooltip relative inline-grid h-[33.6px] w-[33.6px] shrink-0 place-items-center rounded-[0.7rem] border-0 bg-[#e9eef5] p-0 text-center text-[#25364b] shadow-[4px_4px_8px_#2d3238,-3px_-3px_7px_#626a74] transition-[color,transform,box-shadow] duration-[140ms] hover:-translate-y-px hover:text-[#1769aa] hover:shadow-[6px_6px_10px_#2d3238,-4px_-4px_8px_#626a74] focus-visible:outline focus-visible:outline-[3px] focus-visible:outline-offset-[3px] focus-visible:outline-[#f0b900] max-[767px]:hidden min-[768px]:max-[1100px]:h-8 min-[768px]:max-[1100px]:w-8"
                    type="button"
                    :aria-label="messages.header.account"
                    :data-tooltip="messages.header.account"
                    @click="emit('openAuth')"
                >
                    <svg class="h-5 w-5 fill-none stroke-current stroke-[1.7] [stroke-linecap:round] [stroke-linejoin:round]" viewBox="0 0 24 24" aria-hidden="true">
                        <circle cx="12" cy="8" r="3.5" />
                        <path d="M4.8 20c.7-3.2 3.4-5.1 7.2-5.1s6.5 1.9 7.2 5.1" />
                    </svg>
                    <span class="sr-only">{{ authStore.isAuthenticated ? authStore.user?.username : messages.header.account }}</span>
                </button>

                <span
                    class="site-header-tooltip relative inline-grid h-[33.6px] w-[33.6px] shrink-0 place-items-center rounded-[0.7rem] bg-[#e9eef5] p-0 text-center text-[#25364b] shadow-[4px_4px_8px_#2d3238,-3px_-3px_7px_#626a74] max-[767px]:hidden min-[768px]:max-[1100px]:h-8 min-[768px]:max-[1100px]:w-8"
                    role="img"
                    :aria-label="messages.header.favorites"
                    :data-tooltip="messages.header.favorites"
                >
                    <svg class="h-5 w-5 fill-none stroke-current stroke-[1.7] [stroke-linecap:round] [stroke-linejoin:round]" viewBox="0 0 24 24" aria-hidden="true">
                        <path d="M20.4 5.8a5 5 0 0 0-7.1 0L12 7.1l-1.3-1.3a5 5 0 0 0-7.1 7.1L12 21l8.4-8.1a5 5 0 0 0 0-7.1Z" />
                    </svg>
                    <span class="sr-only">{{ messages.header.favorites }}</span>
                </span>

                <button
                    class="site-header-tooltip relative inline-grid h-[33.6px] w-[33.6px] shrink-0 place-items-center rounded-[0.7rem] border-0 bg-[#e9eef5] p-0 text-center text-[#25364b] shadow-[4px_4px_8px_#2d3238,-3px_-3px_7px_#626a74] transition-[color,transform,box-shadow] duration-[140ms] hover:-translate-y-px hover:text-[#1769aa] hover:shadow-[6px_6px_10px_#2d3238,-4px_-4px_8px_#626a74] focus-visible:outline focus-visible:outline-[3px] focus-visible:outline-offset-[3px] focus-visible:outline-[#f0b900] max-[767px]:hidden min-[768px]:max-[1100px]:h-8 min-[768px]:max-[1100px]:w-8"
                    type="button"
                    :aria-label="messages.header.cart"
                    :data-tooltip="messages.header.cart"
                    @click="emit('openCart')"
                >
                    <span class="relative">
                        <svg class="h-5 w-5 fill-none stroke-current stroke-[1.7] [stroke-linecap:round] [stroke-linejoin:round]" viewBox="0 0 24 24" aria-hidden="true">
                            <path d="M3 4h2l2.2 11.1a2 2 0 0 0 2 1.6h7.9a2 2 0 0 0 2-1.6L21 8H6" />
                            <circle cx="10" cy="20" r="1" />
                            <circle cx="18" cy="20" r="1" />
                        </svg>
                        <span v-if="cartStore.cart" class="absolute -right-[0.65rem] -top-[0.45rem] min-w-[1.2rem] rounded-full bg-[#1769aa] px-1 py-[0.08rem] text-[0.68rem] leading-[1.2] text-white">
                            {{ cartStore.itemsCount }}
                        </span>
                    </span>
                    <span class="sr-only">{{ messages.header.cart }}</span>
                </button>

                <button
                    class="site-header-tooltip relative inline-flex h-[33.6px] w-[33.6px] shrink-0 items-center justify-center rounded-[0.7rem] border-0 bg-[#e9eef5] p-0 font-bold text-[#25364b] shadow-[4px_4px_8px_#2d3238,-3px_-3px_7px_#626a74] transition-[color,transform,box-shadow] duration-[140ms] hover:-translate-y-px hover:text-[#1769aa] hover:shadow-[6px_6px_10px_#2d3238,-4px_-4px_8px_#626a74] focus-visible:outline focus-visible:outline-[3px] focus-visible:outline-offset-[3px] focus-visible:outline-[#f0b900]"
                    type="button"
                    :aria-label="languageButtonLabel"
                    :data-tooltip="currentLanguage.name"
                    @click="cycleLanguage"
                >
                    <img class="h-[0.95rem] w-[1.35rem] object-cover" :src="currentLanguage.flag" :alt="currentLanguage.name">
                    <span class="sr-only">{{ currentLanguage.code }}</span>
                </button>

                <button
                    class="site-header-tooltip relative hidden h-[33.6px] w-[33.6px] shrink-0 items-center justify-center rounded-[0.7rem] border-0 bg-[#e9eef5] p-0 font-bold text-[#25364b] shadow-[4px_4px_8px_#2d3238,-3px_-3px_7px_#626a74] transition-[color,transform,box-shadow] duration-[140ms] hover:-translate-y-px hover:text-[#1769aa] hover:shadow-[6px_6px_10px_#2d3238,-4px_-4px_8px_#626a74] focus-visible:outline focus-visible:outline-[3px] focus-visible:outline-offset-[3px] focus-visible:outline-[#f0b900] max-[767px]:inline-flex"
                    type="button"
                    :aria-expanded="isMobileMenuOpen"
                    aria-controls="site-navigation"
                    :aria-label="isMobileMenuOpen ? messages.header.closeMenu : messages.header.openMenu"
                    :data-tooltip="isMobileMenuOpen ? messages.header.closeMenu : messages.header.openMenu"
                    @click="isMobileMenuOpen = !isMobileMenuOpen"
                >
                    <svg class="h-5 w-5 fill-none stroke-current stroke-[1.7] [stroke-linecap:round] [stroke-linejoin:round]" viewBox="0 0 24 24" aria-hidden="true">
                        <path v-if="!isMobileMenuOpen" d="M4 6h16M4 12h16M4 18h16" />
                        <path v-else d="m6 6 12 12M18 6 6 18" />
                    </svg>
                    <span class="sr-only">{{ messages.header.menu }}</span>
                </button>
            </div>
        </div>

        <MainNavigation
            mobile
            :mobile-open="isMobileMenuOpen"
            @close-mobile-menu="isMobileMenuOpen = false"
        />
    </header>
</template>

<style scoped>
.site-header-tooltip::after {
    position: absolute;
    z-index: 10;
    top: calc(100% + 0.45rem);
    left: 50%;
    padding: 0.45rem 0.65rem;
    color: #fff;
    font-size: 0.75rem;
    font-weight: 600;
    line-height: 1.2;
    white-space: nowrap;
    border-radius: 0.4rem;
    background: #25292e;
    box-shadow: 0 4px 10px rgb(0 0 0 / 24%);
    content: attr(data-tooltip);
    opacity: 0;
    pointer-events: none;
    transform: translate(-50%, -0.2rem);
    transition: opacity 120ms ease, transform 120ms ease;
}

.site-header-tooltip:hover::after,
.site-header-tooltip:focus-visible::after {
    opacity: 1;
    transform: translate(-50%, 0);
}

@media (prefers-reduced-motion: reduce) {
    .site-header-tooltip {
        transition: none;
    }

    .site-header-tooltip::after {
        transition: none;
    }
}
</style>
