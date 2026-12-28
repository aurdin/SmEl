<template>
    <main class="home-page">
        <PromoBanner />

        <nav class="customer-links" :aria-label="messages.home.customerLinksAria">
            <div class="customer-links__grid">
                <button class="customer-links__button" type="button" disabled>
                    <svg viewBox="0 0 24 24" aria-hidden="true">
                        <path d="M12 3 19 6v5c0 4.5-2.8 7.8-7 10-4.2-2.2-7-5.5-7-10V6z" />
                        <path d="m8.5 11.5 2.2 2.2 4.8-5" />
                    </svg>
                    {{ messages.home.guarantees }}
                </button>
                <button class="customer-links__button" type="button" disabled>
                    <svg viewBox="0 0 24 24" aria-hidden="true">
                        <path d="M6 3h12v13H6z" />
                        <path d="M9 7h6M9 10h6M8 16l-1 5 5-2 5 2-1-5" />
                    </svg>
                    {{ messages.home.certificates }}
                </button>
                <button class="customer-links__button" type="button" disabled>
                    <svg viewBox="0 0 24 24" aria-hidden="true">
                        <path d="M4 5h16v12H9l-5 4z" />
                        <path d="M8 10h.01M12 10h.01M16 10h.01" />
                    </svg>
                    {{ messages.home.consultations }}
                </button>
                <button class="customer-links__button" type="button" disabled>
                    <svg viewBox="0 0 24 24" aria-hidden="true">
                        <path d="M3 10 12 4l9 6M5 10v10h14V10M9 20v-6h6v6" />
                    </svg>
                    {{ messages.home.aboutStore }}
                </button>
            </div>
        </nav>

        <section class="interior-teaser" aria-labelledby="interior-teaser-title">
            <div class="interior-teaser__media">
                <img
                    class="interior-teaser__image"
                    :src="interiorImage"
                    :alt="messages.home.interiorTitle"
                    loading="lazy"
                />
            </div>

            <div class="interior-teaser__content">
                <h2 id="interior-teaser-title" class="interior-teaser__title">
                    {{ messages.home.interiorTitle }}
                </h2>
                <p class="interior-teaser__description">
                    {{ messages.home.interiorDescription }}
                </p>
            </div>

            <div class="interior-teaser__action">
                <button class="interior-teaser__button" type="button" disabled>
                    {{ messages.home.chooseInterior }}
                    <svg viewBox="0 0 24 24" aria-hidden="true">
                        <path d="M5 12h14M13 6l6 6-6 6" />
                    </svg>
                </button>
            </div>
        </section>

    </main>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import PromoBanner from '../components/PromoBanner.vue'
import interiorImage from '../../pablic/iterior/colors.jpg'
import { translations } from '../config/translations'
import { useLanguageStore } from '../stores/language'

const languageStore = useLanguageStore()
const messages = computed(() => translations[languageStore.locale])
</script>

<style scoped>
.customer-links {
    margin-top: .75rem;
}

.customer-links__grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: clamp(.75rem, 1.5vw, 1.25rem);
}

.customer-links__button {
    display: inline-flex;
    min-width: 0;
    height: 33.6px;
    width: max-content;
    max-width: 100%;
    justify-self: center;
    box-sizing: border-box;
    align-items: center;
    justify-content: center;
    padding: 0 .65rem;
    gap: .4rem;
    color: #2b3b50;
    font: inherit;
    font-size: 13px;
    font-weight: 650;
    line-height: 1.2;
    text-align: center;
    border: 0;
    border-radius: .9rem;
    background: #e9eef5;
    box-shadow: 5px 5px 10px #c7cdd4, -5px -5px 10px #fff;
}

.customer-links__button:disabled {
    cursor: not-allowed;
}

.customer-links__button svg {
    width: 1.2rem;
    height: 1.2rem;
    flex: 0 0 auto;
    fill: none;
    stroke: currentColor;
    stroke-width: 1.7;
    stroke-linecap: round;
    stroke-linejoin: round;
}

.interior-teaser {
    display: grid;
    grid-template-columns: minmax(0, 1fr) minmax(0, 1.4fr) auto;
    align-items: center;
    gap: 1rem;
    margin-top: .75rem;
    padding: clamp(.85rem, 2.2vw, 1.35rem);
    border-radius: 1.25rem;
    background: #e9eef5;
    box-shadow: 7px 7px 16px #c7cdd4, -7px -7px 16px #fff;
}

.interior-teaser__media {
    min-width: 0;
}

.interior-teaser__image {
    display: block;
    width: 38%;
    height: auto;
    border-radius: 1rem;
    object-fit: cover;
}

.interior-teaser__content {
    min-width: 0;
}

.interior-teaser__action {
    display: flex;
    justify-content: flex-end;
}

.interior-teaser__title {
    margin: 0;
    color: #25364b;
    font-size: clamp(1.15rem, 1.8vw, 1.45rem);
    line-height: 1.2;
}

.interior-teaser__description {
    max-width: 42rem;
    margin: .5rem 0 0;
    color: #526174;
    font-size: 14px;
    line-height: 1.4;
}

.interior-teaser__button {
    display: inline-flex;
    height: 33.6px;
    width: max-content;
    max-width: 100%;
    flex: 0 0 auto;
    align-items: center;
    justify-content: center;
    gap: .65rem;
    padding: 0 .85rem;
    color: #fff;
    font: inherit;
    font-size: 13px;
    font-weight: 650;
    border: 0;
    border-radius: .9rem;
    background: #1769aa;
    box-shadow: 5px 5px 10px #aab8c6, -5px -5px 10px #fff;
}

.interior-teaser__button:disabled {
    cursor: not-allowed;
}

.interior-teaser__button svg {
    width: 1.2rem;
    height: 1.2rem;
    fill: none;
    stroke: currentColor;
    stroke-width: 1.8;
    stroke-linecap: round;
    stroke-linejoin: round;
}

@media (max-width: 1100px) {

}

@media (max-width: 767px) {
    .customer-links__grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .interior-teaser {
        grid-template-columns: minmax(0, 1fr);
        align-items: stretch;
        gap: .75rem;
        border-radius: .9rem;
    }

    .interior-teaser__action {
        justify-content: stretch;
    }

    .interior-teaser__image {
        width: 42%;
    }

    .interior-teaser__button {
        justify-self: start;
    }
}
</style>
