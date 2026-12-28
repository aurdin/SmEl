<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref } from 'vue'
import { RouterLink } from 'vue-router'
import logoUrl from '../../pablic/SE.png'
import { siteContacts } from '../config/site'
import { translations } from '../config/translations'
import { useLanguageStore } from '../stores/language'

const isMobile = ref(false)
const expandedSections = ref(new Set<string>())
let mobileQuery: MediaQueryList | undefined
const languageStore = useLanguageStore()
const messages = computed(() => translations[languageStore.locale])
const copyright = computed(() =>
    messages.value.footer.copyright.replace('{year}', String(new Date().getFullYear())),
)

const syncViewport = () => {
    if (!mobileQuery) return

    isMobile.value = mobileQuery.matches
    if (!isMobile.value) expandedSections.value = new Set()
}

const sectionIsExpanded = (section: string) =>
    !isMobile.value || expandedSections.value.has(section)

const toggleSection = (section: string) => {
    if (!isMobile.value) return

    const next = new Set(expandedSections.value)
    if (next.has(section)) {
        next.delete(section)
    } else {
        next.add(section)
    }
    expandedSections.value = next
}

onMounted(() => {
    mobileQuery = window.matchMedia('(max-width: 767px)')
    syncViewport()
    mobileQuery.addEventListener('change', syncViewport)
})

onUnmounted(() => {
    mobileQuery?.removeEventListener('change', syncViewport)
})
</script>

<template>
    <footer class="site-footer" :aria-label="messages.footer.aria">
        <div class="site-footer__columns">
            <section class="site-footer__column">
                <h2 class="site-footer__heading">
                    <button type="button" :disabled="!isMobile" :aria-expanded="sectionIsExpanded('buyers')"
                        aria-controls="site-footer-buyers" @click="toggleSection('buyers')">
                        {{ messages.footer.buyers }}
                        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>
                    </button>
                </h2>
                <ul id="site-footer-buyers" v-show="sectionIsExpanded('buyers')" class="site-footer__list">
                    <li>{{ messages.footer.delivery }}</li>
                    <li><RouterLink to="/payment">{{ messages.footer.payment }}</RouterLink></li>
                    <li>{{ messages.footer.guarantees }}</li>
                    <li>{{ messages.footer.certificates }}</li>
                    <li>{{ messages.footer.consultation }}</li>
                </ul>
            </section>

            <section id="site-footer-contacts" class="site-footer__column">
                <h2 class="site-footer__heading">
                    <button type="button" :disabled="!isMobile" :aria-expanded="sectionIsExpanded('contacts')"
                        aria-controls="site-footer-contact-details" @click="toggleSection('contacts')">
                        {{ messages.footer.contacts }}
                        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>
                    </button>
                </h2>
                <div id="site-footer-contact-details" v-show="sectionIsExpanded('contacts')" class="site-footer__content">
                    <div class="site-footer__contacts-grid">
                        <ul class="site-footer__list site-footer__list--contacts">
                            <li v-for="phone in siteContacts.phones" :key="phone.href">
                                <a :href="`tel:${phone.href}`">{{ phone.display }}</a>
                            </li>
                            <li><a :href="`mailto:${siteContacts.email}`">{{ siteContacts.email }}</a></li>
                        </ul>
                        <ul class="site-footer__list site-footer__list--contacts">
                            <li>{{ messages.footer.address }}</li>
                            <li v-for="hours in messages.footer.openingHours" :key="hours">{{ hours }}</li>
                        </ul>
                    </div>
                </div>
            </section>

            <section class="site-footer__column">
                <h2 class="site-footer__heading">
                    <button type="button" :disabled="!isMobile" :aria-expanded="sectionIsExpanded('information')"
                        aria-controls="site-footer-information" @click="toggleSection('information')">
                        {{ messages.footer.information }}
                        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>
                    </button>
                </h2>
                <ul id="site-footer-information" v-show="sectionIsExpanded('information')" class="site-footer__list">
                    <li>{{ messages.footer.aboutStore }}</li>
                    <li><a href="#site-footer-contacts">{{ messages.footer.contacts }}</a></li>
                    <li>{{ messages.footer.privacyPolicy }}</li>
                    <li>{{ messages.footer.termsOfUse }}</li>
                </ul>
            </section>
        </div>

        <div class="site-footer__bottom">
            <span class="site-footer__bottom-item">{{ copyright }}</span>
            <RouterLink class="site-footer__brand" to="/" :aria-label="messages.footer.homeLinkAria">
                <img :src="logoUrl" :alt="messages.footer.logoAlt">
            </RouterLink>
            <span class="site-footer__bottom-item site-footer__bottom-item--right">
                {{ messages.footer.allRightsReserved }}
            </span>
        </div>
    </footer>
</template>

<style scoped>
.site-footer {
    margin-top: 1rem;
    padding: .4rem clamp(1rem, 3vw, 2.75rem) .2rem;
    color: #fff;
    font-size: 13px;
    line-height: 1.2;
    border-radius: 1.35rem 1.35rem 0 0;
    background: #1f2d3d;
    box-shadow: 8px 8px 18px #a9b0b8, -8px -8px 18px #fff;
}

.site-footer__columns {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: clamp(1rem, 2.5vw, 2rem);
}

.site-footer__column {
    min-width: 0;
}

.site-footer__heading {
    margin: 0 0 .45rem;
    font-size: 13px;
    line-height: 1.2;
}

.site-footer__heading button {
    display: flex;
    width: 100%;
    align-items: center;
    justify-content: space-between;
    padding: 0;
    color: inherit;
    font: inherit;
    font-weight: 750;
    text-align: left;
    border: 0;
    background: transparent;
}

.site-footer__heading button:disabled {
    cursor: default;
}

.site-footer__heading svg {
    display: none;
    width: 1.15rem;
    height: 1.15rem;
    flex: 0 0 auto;
    fill: none;
    stroke: currentColor;
    stroke-width: 1.8;
    stroke-linecap: round;
    stroke-linejoin: round;
}

.site-footer__brand {
    display: inline-flex;
    align-items: center;
    justify-content: center;
}

.site-footer__brand img {
    display: block;
    width: 32px;
    height: 32px;
    object-fit: contain;
}

.site-footer__content,
.site-footer__list {
    margin: 0;
}

.site-footer__column:has(.site-footer__contacts-grid) > .site-footer__heading button {
    justify-content: center;
    text-align: center;
}

.site-footer__contacts-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: .8rem;
}

.site-footer__list {
    display: grid;
    gap: .3rem;
    padding: 0;
    color: #b8c5d6;
    line-height: 1.2;
    list-style: none;
}

.site-footer__list a {
    color: inherit;
    text-decoration: none;
}

.site-footer__list a:hover,
.site-footer__list a:focus-visible {
    color: #6fc0ff;
    text-decoration: underline;
}

.site-footer__bottom {
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    align-items: center;
    gap: 1rem;
    margin: .65rem calc(clamp(1rem, 3vw, 2.75rem) * -1) 0;
    padding: .25rem clamp(1rem, 3vw, 2.75rem);
    color: #fff;
    font-size: 10px;
    background: #1769aa;
}

.site-footer__bottom-item {
    min-width: 0;
}

.site-footer__bottom-item--right {
    text-align: right;
}

@media (min-width: 768px) and (max-width: 1100px) {
    .site-footer__columns {
        grid-template-columns: repeat(2, minmax(0, 1fr));
        row-gap: 1.75rem;
    }

    .site-footer__bottom {
        grid-template-columns: auto 1fr auto;
        gap: .75rem;
    }

    .site-footer__bottom .site-footer__brand {
        order: 2;
    }

    .site-footer__bottom-item--right {
        order: 3;
    }
}

@media (max-width: 767px) {
    .site-footer {
        padding: .45rem 1rem .25rem;
        border-radius: 1rem 1rem 0 0;
    }

    .site-footer__columns {
        display: block;
    }

    .site-footer__column {
        padding: .65rem 0;
        border-bottom: 1px solid rgb(255 255 255 / 14%);
    }

    .site-footer__heading {
        margin: 0;
    }

    .site-footer__heading button {
        min-height: 2.5rem;
        cursor: pointer;
    }

    .site-footer__heading svg {
        display: block;
        transition: transform 150ms ease;
    }

    .site-footer__heading button[aria-expanded='true'] svg {
        transform: rotate(180deg);
    }

    .site-footer__content {
        padding-top: .5rem;
    }

    .site-footer__content .site-footer__contacts-grid {
        grid-template-columns: minmax(0, 1fr);
        gap: .45rem;
    }

    .site-footer__content .site-footer__list + .site-footer__list {
        padding-top: 0;
    }

    .site-footer__bottom {
        display: flex;
        flex-direction: column;
        gap: .4rem;
        margin: .6rem -1rem 0;
        padding: .45rem 1rem;
        font-size: 10px;
    }

    .site-footer__bottom-item--right {
        text-align: center;
    }
}

@media (prefers-reduced-motion: reduce) {
    .site-footer__heading svg {
        transition: none;
    }
}
</style>
