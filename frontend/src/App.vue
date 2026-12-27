<script setup lang="ts">
import { onMounted, watch } from 'vue'
import { RouterView } from 'vue-router'
import { useAuthStore } from './stores/auth'
import { useCartStore } from './stores/cart'
import { useLanguageStore } from './stores/language'

const authStore = useAuthStore()
const cartStore = useCartStore()
const languageStore = useLanguageStore()

watch(
    () => languageStore.locale,
    (locale) => {
        document.documentElement.lang = locale
    },
    { immediate: true },
)

onMounted(async () => {
    await authStore.initialize()
    await cartStore.fetchCart()
})
</script>

<template>
    <RouterView />
</template>
