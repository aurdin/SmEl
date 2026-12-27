<script setup lang="ts">
import { nextTick, ref } from 'vue'
import { RouterView } from 'vue-router'
import MainNavigation from '../components/MainNavigation.vue'
import SiteHeader from '../components/SiteHeader.vue'
import SiteFooter from '../components/SiteFooter.vue'
import AuthPanel from '../components/AuthPanel.vue'
import CartPanel from '../components/CartPanel.vue'

const activePanel = ref<'auth' | 'cart' | null>(null)
const panelTarget = ref<HTMLElement | null>(null)

const togglePanel = async (panel: 'auth' | 'cart') => {
    if (activePanel.value === panel) {
        activePanel.value = null
        return
    }

    activePanel.value = panel
    await nextTick()
    panelTarget.value?.scrollIntoView({ behavior: 'smooth', block: 'start' })
    panelTarget.value?.focus({ preventScroll: true })
}
</script>

<template>
    <div class="shop-layout">
        <SiteHeader @open-auth="togglePanel('auth')" @open-cart="togglePanel('cart')" />
        <MainNavigation />

        <div class="shop-layout__page">
            <RouterView />
        </div>

        <section v-if="activePanel" ref="panelTarget" class="shop-layout__panel" tabindex="-1"
            :aria-label="activePanel === 'auth' ? 'Авторизация' : 'Корзина'">
            <button class="shop-layout__panel-close" type="button" aria-label="Закрыть панель"
                @click="activePanel = null">
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18" /></svg>
            </button>
            <AuthPanel v-if="activePanel === 'auth'" />
            <CartPanel v-else />
        </section>

        <SiteFooter />
    </div>
</template>

<style scoped>
.shop-layout__panel {
    position: relative;
    margin: 1.5rem clamp(1rem, 3vw, 2.75rem);
    padding: clamp(1.25rem, 3vw, 2rem);
    color: #25364b;
    border-radius: 1.1rem;
    background: #e9eef5;
    box-shadow: 7px 7px 16px #c7cdd4, -7px -7px 16px #fff;
}

.shop-layout__panel-close {
    position: absolute;
    top: .75rem;
    right: .75rem;
    display: grid;
    width: 2.5rem;
    height: 2.5rem;
    place-items: center;
    padding: 0;
    color: inherit;
    border: 0;
    border-radius: 50%;
    background: #e9eef5;
    box-shadow: 4px 4px 8px #c7cdd4, -4px -4px 8px #fff;
    cursor: pointer;
}

.shop-layout__panel-close svg {
    width: 1.2rem;
    height: 1.2rem;
    fill: none;
    stroke: currentColor;
    stroke-width: 1.8;
    stroke-linecap: round;
}

.shop-layout__panel-close:focus-visible {
    outline: 3px solid #f0b900;
    outline-offset: 3px;
}
</style>
