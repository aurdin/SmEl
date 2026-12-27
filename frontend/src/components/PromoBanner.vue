<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref } from 'vue'
import banner1 from '../../pablic/banners/img1.webp'
import banner2 from '../../pablic/banners/img2.png'
import banner3 from '../../pablic/banners/img3.webp'
import banner4 from '../../pablic/banners/img4.webp'
import backgroundImage from '../../pablic/banners/fon.webp'
import text1 from '../../pablic/banners/text1.txt?raw'
import text2 from '../../pablic/banners/text2.txt?raw'
import text3 from '../../pablic/banners/text3.txt?raw'
import text4 from '../../pablic/banners/text4.txt?raw'
import { translations } from '../config/translations'
import { useLanguageStore } from '../stores/language'

const images = [banner1, banner2, banner3, banner4]
const promoTexts = [text1, text2, text3, text4]
const languageStore = useLanguageStore()
const messages = computed(() => translations[languageStore.locale])
const activeIndex = ref(0)
const autoplayPaused = ref(false)
let autoplayId: ReturnType<typeof setInterval> | undefined
let pointerStartX: number | undefined

function photoLabel(number: number) {
    return messages.value.promo.showPhoto.replace('{number}', String(number))
}

const captionLines = computed(() =>
    promoTexts[activeIndex.value]
        .trim()
        .split(/\r?\n/)
        .flatMap((line) => line.trim().split(/(?<=[.!?])\s+/))
        .filter((line) => line.length > 0),
)

function clearAutoplay() {
    if (autoplayId) {
        clearInterval(autoplayId)
        autoplayId = undefined
    }
}

function pauseAutoplay() {
    autoplayPaused.value = true
    clearAutoplay()
}

function resumeAutoplay() {
    autoplayPaused.value = false
    clearAutoplay()
    autoplayId = setInterval(() => showSlide(activeIndex.value + 1), 7000)
}

function toggleAutoplay() {
    if (autoplayPaused.value) {
        resumeAutoplay()
    } else {
        pauseAutoplay()
    }
}

function showSlide(index: number) {
    activeIndex.value = (index + images.length) % images.length
}

function selectSlide(index: number) {
    pauseAutoplay()
    showSlide(index)
}

function showPrevious() {
    selectSlide(activeIndex.value - 1)
}

function showNext() {
    selectSlide(activeIndex.value + 1)
}

function onPointerDown(event: PointerEvent) {
    if (!event.isPrimary) return
    pointerStartX = event.clientX
}

function onPointerUp(event: PointerEvent) {
    if (pointerStartX === undefined) return
    const distance = event.clientX - pointerStartX
    pointerStartX = undefined

    if (Math.abs(distance) < 48) return

    pauseAutoplay()
    showSlide(activeIndex.value + (distance < 0 ? 1 : -1))
}

function onPointerCancel() {
    pointerStartX = undefined
}

onMounted(() => {
    autoplayId = setInterval(() => showSlide(activeIndex.value + 1), 7000)
})

onUnmounted(clearAutoplay)
</script>

<template>
    <section
        class="promo-banner"
        :aria-label="messages.promo.bannerAria"
        :aria-roledescription="messages.promo.carouselRoleDescription"
        @pointerdown="onPointerDown"
        @pointerup="onPointerUp"
        @pointercancel="onPointerCancel"
    >
        <div class="promo-banner__viewport">
            <div
                class="promo-banner__caption"
                :style="{ backgroundImage: `url(${backgroundImage})` }"
            >
                <span
                    v-for="(line, lineIndex) in captionLines"
                    :key="lineIndex"
                    class="promo-banner__line"
                >
                    {{ line }}
                </span>
            </div>
            <Transition name="promo-banner-fade" mode="out-in">
                <img
                    :key="activeIndex"
                    class="promo-banner__image"
                    :src="images[activeIndex]"
                    alt=""
                    draggable="false"
                    fetchpriority="high"
                />
            </Transition>
        </div>

        <div class="promo-banner__controls">
            <button
                class="promo-banner__arrow promo-banner__arrow--previous"
                type="button"
                :aria-label="messages.promo.previousPhoto"
                @click="showPrevious"
            >
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6" /></svg>
            </button>
            <div class="promo-banner__indicators" :aria-label="messages.promo.choosePhoto">
                <button
                    v-for="(_, index) in images"
                    :key="index"
                    class="promo-banner__indicator"
                    :class="{ 'promo-banner__indicator--active': index === activeIndex }"
                    type="button"
                    :aria-label="photoLabel(index + 1)"
                    :aria-current="index === activeIndex ? 'true' : undefined"
                    @click="selectSlide(index)"
                />
            </div>
            <button
                class="promo-banner__arrow promo-banner__arrow--next"
                type="button"
                :aria-label="messages.promo.nextPhoto"
                @click="showNext"
            >
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 18 6-6-6-6" /></svg>
            </button>
            <button
                class="promo-banner__playback"
                type="button"
                :aria-label="autoplayPaused ? messages.promo.resumeAutoplay : messages.promo.pauseAutoplay"
                :title="autoplayPaused ? messages.promo.resumeAutoplay : messages.promo.pauseAutoplay"
                @click="toggleAutoplay"
            >
                <svg viewBox="0 0 24 24" aria-hidden="true">
                    <path v-if="autoplayPaused" d="m9 6 9 6-9 6z" />
                    <path v-else d="M8 6v12M16 6v12" />
                </svg>
            </button>
        </div>
    </section>
</template>

<style scoped>
.promo-banner {
    --banner-surface: #e9eef5;
    --banner-blue: #1769aa;
    --banner-yellow: #ecf000;

    position: relative;
    display: flex;
    box-sizing: border-box;
    width: 100%;
    height: clamp(13.5rem, 25.5vw, 23.25rem);
    flex-direction: column;
    gap: .7rem;
    padding: clamp(.75rem, 1.7vw, 1.25rem);
    overflow: hidden;
    border-radius: 1.35rem;
    background: var(--banner-surface);
    box-shadow: 8px 8px 18px #c7cdd4, -8px -8px 18px #fff;
    touch-action: pan-y;
}

.promo-banner__viewport,
.promo-banner__image {
    width: 100%;
    height: 100%;
}

.promo-banner__viewport {
    min-height: 0;
    flex: 1 1 auto;
    display: grid;
    grid-template-columns: minmax(0, 1fr) minmax(0, 2fr);
    align-items: stretch;
    justify-content: stretch;
    overflow: hidden;
    border-radius: .8rem;
    background: linear-gradient(90deg, #fff 0%, #1769aa 100%);
    box-shadow: inset 5px 5px 10px #c8cfd7, inset -5px -5px 10px #fff;
}

.promo-banner__caption {
    grid-column: 1;
    display: flex;
    min-width: 0;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    padding: clamp(.75rem, 2vw, 1.5rem);
    color: var(--banner-yellow);
    font-size: clamp(.75rem, 1.5vw, 1.625rem);
    font-weight: 800;
    line-height: 1.1;
    text-align: center;
    text-wrap: balance;
    background-position: center;
    background-repeat: no-repeat;
    background-size: cover;
}

.promo-banner__line {
    display: block;
}

.promo-banner__image {
    display: block;
    grid-column: 2;
    width: auto;
    height: 100%;
    max-width: 100%;
    justify-self: end;
    object-fit: contain;
    user-select: none;
}

.promo-banner__controls {
    display: flex;
    flex: 0 0 auto;
    align-items: center;
    justify-content: center;
    gap: clamp(.4rem, 1vw, .75rem);
}

.promo-banner__arrow,
.promo-banner__playback {
    display: grid;
    width: 2.1rem;
    height: 2.1rem;
    place-items: center;
    padding: 0;
    color: #25364b;
    border: 0;
    border-radius: 50%;
    background: var(--banner-surface);
    box-shadow: 5px 5px 10px #aeb7c2, -5px -5px 10px rgb(255 255 255 / 86%);
    cursor: pointer;
    transition: color 140ms ease, box-shadow 140ms ease;
}

.promo-banner__arrow:hover,
.promo-banner__playback:hover {
    color: var(--banner-blue);
    box-shadow: 7px 7px 13px #aeb7c2, -6px -6px 12px rgb(255 255 255 / 90%);
}

.promo-banner__arrow:active,
.promo-banner__playback:active {
    box-shadow: inset 4px 4px 8px #b8c0ca, inset -4px -4px 8px #fff;
}

.promo-banner__arrow:focus-visible,
.promo-banner__playback:focus-visible,
.promo-banner__indicator:focus-visible {
    outline: 3px solid var(--banner-yellow);
    outline-offset: 3px;
}

.promo-banner__arrow svg {
    width: 1.5rem;
    height: 1.5rem;
    fill: none;
    stroke: currentColor;
    stroke-width: 2;
    stroke-linecap: round;
    stroke-linejoin: round;
}

.promo-banner__playback {
    border-radius: .7rem;
}

.promo-banner__playback svg {
    width: 1.2rem;
    height: 1.2rem;
    fill: none;
    stroke: currentColor;
    stroke-width: 2;
    stroke-linecap: round;
    stroke-linejoin: round;
}

.promo-banner__indicators {
    display: flex;
    align-items: center;
    gap: .2rem;
    padding: .3rem .4rem;
    border-radius: 999px;
    background: var(--banner-surface);
    box-shadow: 4px 4px 9px #aeb7c2, -4px -4px 9px rgb(255 255 255 / 82%);
}

.promo-banner__indicator {
    display: grid;
    width: 2.1rem;
    height: 2.1rem;
    flex: 0 0 auto;
    place-items: center;
    padding: 0;
    border: 0;
    border-radius: 999px;
    background: transparent;
    cursor: pointer;
}

.promo-banner__indicator::after {
    width: .65rem;
    height: .65rem;
    border-radius: inherit;
    background: #aab4c0;
    content: '';
    transition: width 160ms ease, background-color 160ms ease, box-shadow 160ms ease;
}

.promo-banner__indicator--active::after {
    width: 1.45rem;
    background: var(--banner-blue);
    box-shadow: inset 1px 1px 2px rgb(0 0 0 / 18%);
}

.promo-banner-fade-enter-active,
.promo-banner-fade-leave-active { transition: opacity 220ms ease; }
.promo-banner-fade-enter-from,
.promo-banner-fade-leave-to { opacity: 0; }

@media (max-width: 1100px) {
    .promo-banner {
        height: clamp(12rem, 31.5vw, 18.75rem);
        border-radius: 1.1rem;
    }

    .promo-banner__arrow,
    .promo-banner__playback,
    .promo-banner__indicator {
        width: 2rem;
        height: 2rem;
    }
}

@media (max-width: 767px) {
    .promo-banner {
        height: auto;
        aspect-ratio: 16 / 15;
        max-height: 54vh;
        border-radius: .9rem;
        gap: .5rem;
        padding: .75rem;
    }

    .promo-banner__controls { gap: .3rem; }
}

@media (prefers-reduced-motion: reduce) {
    .promo-banner__arrow,
    .promo-banner__playback,
    .promo-banner__indicator::after,
    .promo-banner-fade-enter-active,
    .promo-banner-fade-leave-active { transition: none; }
}
</style>
