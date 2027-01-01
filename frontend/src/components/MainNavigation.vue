<script setup lang="ts">
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { translations } from '../config/translations'
import { useLanguageStore } from '../stores/language'

const languageStore = useLanguageStore()
const messages = computed(() => translations[languageStore.locale])
const props = withDefaults(
    defineProps<{
        mobile?: boolean
        mobileOpen?: boolean
    }>(),
    {
        mobile: false,
        mobileOpen: false,
    },
)
const emit = defineEmits<{
    closeMobileMenu: []
}>()
</script>

<template>
    <nav
        :id="props.mobile ? 'site-navigation' : undefined"
        class="main-navigation"
        :class="{
            'main-navigation--mobile': props.mobile,
            'main-navigation--mobile-open': props.mobileOpen,
        }"
        :aria-label="messages.navigation.shopSections"
    >
        <RouterLink
            class="main-navigation__item main-navigation__item--catalog"
            to="/catalog"
            @click="props.mobile && emit('closeMobileMenu')"
        >
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h7v6H4zM13 5h7v6h-7zM4 13h7v6H4zM13 13h7v6h-7z" /></svg>
            <span>{{ messages.navigation.catalog }}</span>
        </RouterLink>

        <button class="main-navigation__item" type="button" disabled>
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 2.2 5.1 5.5.5-4.2 3.6 1.3 5.4-4.8-2.9-4.8 2.9 1.3-5.4-4.2-3.6 5.5-.5z" /></svg>
            <span>{{ messages.navigation.offers }}</span>
        </button>

        <RouterLink
            class="main-navigation__item"
            to="/discounts"
            @click="props.mobile && emit('closeMobileMenu')"
        >
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16v13H4zM8 7V5a4 4 0 0 1 8 0v2M8 13h8" /></svg>
            <span>{{ messages.navigation.discounts }}</span>
        </RouterLink>

        <RouterLink class="main-navigation__item" to="/payment" @click="props.mobile && emit('closeMobileMenu')">
            <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2" /><path d="M3 10h18M7 15h4" /></svg>
            <span>{{ messages.navigation.payment }}</span>
        </RouterLink>

        <RouterLink class="main-navigation__item" to="/delivery" @click="props.mobile && emit('closeMobileMenu')">
            <svg viewBox="0 0 24 24" aria-hidden="true">
                <path d="M3 6h12v11H3zM15 10h4l3 3v4h-7z" />
                <circle cx="7.5" cy="18" r="1.5" />
                <circle cx="18.5" cy="18" r="1.5" />
            </svg>
            <span>{{ messages.navigation.delivery }}</span>
        </RouterLink>

        <RouterLink class="main-navigation__item" to="/about" @click="props.mobile && emit('closeMobileMenu')">
            <svg viewBox="0 0 24 24" aria-hidden="true">
                <circle cx="12" cy="12" r="9" />
                <path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0-18" />
            </svg>
            <span>{{ messages.navigation.aboutCompany }}</span>
        </RouterLink>
    </nav>
</template>

<style scoped>
.main-navigation {
    display: grid;
    grid-template-columns: repeat(7, minmax(0, 1fr));
    gap: clamp(.4rem, .9vw, .75rem);
    padding: .75rem clamp(1rem, 3vw, 2.75rem);
}

.main-navigation--mobile { display: none; }

.main-navigation__item {
    display: inline-flex;
    min-width: 0;
    width: max-content;
    max-width: 100%;
    justify-self: center;
    height: 33.6px;
    box-sizing: border-box;
    align-items: center;
    justify-content: center;
    gap: .3rem;
    padding: 0 .65rem;
    color: #2b3b50;
    font: inherit;
    font-size: 13px;
    font-weight: 650;
    line-height: 1.2;
    text-align: center;
    text-decoration: none;
    border: 0;
    border-radius: .9rem;
    background: #e9eef5;
    box-shadow: 5px 5px 10px #c7cdd4, -5px -5px 10px #fff;
    transition: transform 140ms ease, box-shadow 140ms ease, color 140ms ease;
}

button.main-navigation__item { cursor: not-allowed; }

.main-navigation__item svg {
    width: 1.05rem;
    height: 1.05rem;
    flex: 0 0 auto;
    fill: none;
    stroke: currentColor;
    stroke-width: 1.7;
    stroke-linecap: round;
    stroke-linejoin: round;
}

.main-navigation__item--catalog {
    color: #25364b;
    background: #f0b900;
    box-shadow: 5px 5px 10px #b6a65e, -5px -5px 10px #fff;
}

.main-navigation__item:hover {
    transform: translateY(-2px);
    box-shadow: 7px 8px 13px #c2c9d1, -6px -6px 12px #fff;
}

.main-navigation__item--catalog:hover {
    color: #25364b;
    background: #ffca24;
    box-shadow: 7px 8px 13px #b6a65e, -6px -6px 12px #fff;
}

.main-navigation__item:active {
    transform: translateY(0);
    box-shadow: inset 4px 4px 8px rgb(20 51 78 / 30%), inset -4px -4px 8px rgb(255 255 255 / 22%);
}

.main-navigation__item:focus-visible {
    outline: 3px solid #f0b900;
    outline-offset: 3px;
}

@media (min-width: 768px) and (max-width: 1100px) {
    .main-navigation { grid-template-columns: repeat(4, minmax(0, 1fr)); }
    .main-navigation__item { height: 33.6px; }
}

@media (max-width: 767px) {
    .main-navigation { display: none; }

    .main-navigation--mobile {
        grid-template-columns: minmax(0, 1fr);
        gap: .3rem;
        margin-top: .5rem;
        padding: .45rem;
        border-radius: 1rem;
        background: #515862;
        box-shadow: inset 4px 4px 8px #25292e, inset -4px -4px 8px #4d545d;
    }

    .main-navigation--mobile.main-navigation--mobile-open { display: grid; }

    .main-navigation--mobile .main-navigation__item {
        height: 33.6px;
        width: 100%;
        max-width: none;
        justify-self: stretch;
        justify-content: flex-start;
    }
}
</style>
