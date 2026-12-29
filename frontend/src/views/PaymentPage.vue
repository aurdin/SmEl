<script setup lang="ts">

import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { translations } from '../config/translations'
import { useLanguageStore } from '../stores/language'

import paymentUk from '../../../docs/CONTENT/payment/uk.md?raw'
import paymentEn from '../../../docs/CONTENT/payment/en.md?raw'
import paymentRu from '../../../docs/CONTENT/payment/ru.md?raw'

const languageStore = useLanguageStore()

const paymentFiles = {
    uk: paymentUk,
    en: paymentEn,
    ru: paymentRu,
}

interface MarkdownBlock {
    type: 'heading' | 'paragraph'
    level?: number
    text: string
    html: string
}

function escapeHtml(value: string): string {
    return value
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;')
}

function parseMarkdown(source: string): MarkdownBlock[] {
    const blocks: MarkdownBlock[] = []
    const lines = source.split(/\r?\n/)
    let paragraph: string[] = []

    const flushParagraph = () => {
        if (!paragraph.length) return

        const text = paragraph.join(' ').trim()
        const html = escapeHtml(text).replace(
            /\*\*(.+?)\*\*/g,
            '<strong>$1</strong>',
        )

        blocks.push({ type: 'paragraph', text, html })
        paragraph = []
    }

    for (const line of lines) {
        const heading = line.match(/^(#{1,6})\s+(.+)$/)

        if (heading) {
            flushParagraph()
            blocks.push({
                type: 'heading',
                level: heading[1].length,
                text: heading[2].trim(),
                html: escapeHtml(heading[2].trim()),
            })
        } else if (line.trim()) {
            paragraph.push(line.trim())
        } else {
            flushParagraph()
        }
    }

    flushParagraph()
    return blocks
}

const messages = computed(() => {
    const common = translations[languageStore.locale].payment
    const blocks = parseMarkdown(paymentFiles[languageStore.locale])

    const headings = blocks.filter(block => block.type === 'heading')
    const paragraphs = blocks.filter(block => block.type === 'paragraph')

    return {
        ...common,
        title: headings[0]?.text ?? '',
        intro: paragraphs[0]?.text ?? '',
        currencyNotice: paragraphs[1]?.text ?? '',
        cashTitle: headings[1]?.text ?? '',
        cashDescription: paragraphs[2]?.html ?? '',
        officeAddress: paragraphs[3]?.text ?? '',
        cashlessTitle: headings[2]?.text ?? '',
        legalTitle: headings[3]?.text ?? '',
        legalDescription: paragraphs[4]?.text ?? '',
        individualTitle: headings[4]?.text ?? '',
        individualDescription: paragraphs[5]?.text ?? '',
        validityTitle: headings[5]?.text ?? '',
        validityDescription: paragraphs[6]?.text ?? '',
        warningTitle: headings[6]?.text ?? '',
        warningDescription: paragraphs[7]?.text ?? '',
    }
})

</script>

<template>
    <main class="payment-page">
        <nav class="payment-breadcrumbs" :aria-label="messages.breadcrumbsLabel">
            <RouterLink to="/" :aria-label="messages.home">
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z" /></svg>
            </RouterLink>
            <span class="payment-breadcrumbs__separator" aria-hidden="true">›</span>
            <span>{{ messages.information }}</span>
            <span class="payment-breadcrumbs__separator" aria-hidden="true">›</span>
            <span aria-current="page">{{ messages.title }}</span>
        </nav>

        <header class="payment-intro">
            <span class="payment-intro__icon" aria-hidden="true">
                <svg viewBox="0 0 64 64"><rect x="9" y="13" width="43" height="35" rx="7" /><path d="M10 25h41M17 38h12" /><circle cx="49" cy="48" r="12" class="payment-intro__check-circle" /><path d="m43 48 4 4 8-9" class="payment-intro__check" /></svg>
            </span>
            <div class="payment-intro__copy">
                <h1>{{ messages.title }}</h1>
                <p>{{ messages.intro }}</p>
            </div>
        </header>

        <aside class="payment-currency" role="note">
            <span class="payment-currency__icon" aria-hidden="true">i</span>
            <strong>{{ messages.currencyNotice }}</strong>
        </aside>

        <section class="payment-grid" :aria-label="messages.optionsLabel">
            <article class="payment-card payment-card--cash">
                <span class="payment-card__icon" aria-hidden="true">
                    <svg viewBox="0 0 48 48"><rect x="5" y="12" width="38" height="28" rx="6" /><path d="M8 19h32M13 31h8" /><circle cx="34" cy="31" r="2" /></svg>
                </span>
                <h2>{{ messages.cashTitle }}</h2>
                <p class="payment-card__description" v-html="messages.cashDescription" />
                <div class="payment-card__address">
                    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z" /><circle cx="12" cy="10" r="2.5" /></svg>
                    <p>{{ messages.officeAddress }}</p>
                </div>
            </article>

            <article class="payment-card payment-card--cashless">
                <span class="payment-card__icon" aria-hidden="true">
                    <svg viewBox="0 0 48 48"><path d="m5 17 19-12 19 12zM9 20v19m10-19v19m10-19v19m10-19v19M5 42h38" /></svg>
                </span>
                <h2>{{ messages.cashlessTitle }}</h2>
                <div class="payment-subcards">
                    <section class="payment-subcard">
                        <span class="payment-subcard__icon" aria-hidden="true">
                            <svg viewBox="0 0 24 24"><rect x="3" y="8" width="18" height="12" rx="2" /><path d="M8 8V6a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M8 13h8" /></svg>
                        </span>
                        <div>
                            <h3>{{ messages.legalTitle }}</h3>
                            <p>{{ messages.legalDescription }}</p>
                        </div>
                    </section>
                    <section class="payment-subcard">
                        <span class="payment-subcard__icon" aria-hidden="true">
                            <svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4" /><path d="M4 21v-2a8 8 0 0 1 16 0v2z" /></svg>
                        </span>
                        <div>
                            <h3>{{ messages.individualTitle }}</h3>
                            <p>{{ messages.individualDescription }}</p>
                        </div>
                    </section>
                </div>
            </article>
        </section>

        <aside class="payment-validity">
            <span class="payment-validity__icon" aria-hidden="true">
                <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></svg>
            </span>
            <div>
                <h2>{{ messages.validityTitle }}</h2>
                <p>{{ messages.validityDescription }}</p>
            </div>
        </aside>

        <aside class="payment-warning" role="note">
            <span class="payment-warning__icon" aria-hidden="true">!</span>
            <div>
                <h2>{{ messages.warningTitle }}</h2>
                <p>{{ messages.warningDescription }}</p>
            </div>
        </aside>
    </main>
</template>

<style scoped>
.payment-page {
    --payment-bg: #e9edf5;
    --payment-ink: #202d45;
    --payment-muted: #53627a;
    --payment-blue: #2678e8;
    display: grid;
    gap: clamp(.75rem, 1.4vw, 1.1rem);
    padding: clamp(.8rem, 2vw, 1.6rem);
    color: var(--payment-ink);
    background: var(--payment-bg);
}
.payment-breadcrumbs {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: .5rem;
    min-height: 1.75rem;
    color: #34435b;
    font-size: 13px;
}
.payment-breadcrumbs a { display: inline-flex; color: inherit; }
.payment-breadcrumbs svg { width: 1.25rem; height: 1.25rem; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.payment-breadcrumbs__separator { color: #8490a2; font-size: 1.25rem; }
.payment-intro { display: flex; align-items: center; gap: clamp(1rem, 2.5vw, 1.9rem); padding: .25rem .4rem .5rem; }
.payment-intro__icon, .payment-card__icon, .payment-subcard__icon, .payment-validity__icon {
    display: grid;
    flex: 0 0 auto;
    place-items: center;
    color: #34435f;
    background: #e9edf5;
    box-shadow: 7px 7px 14px #c8ced9, -7px -7px 14px #fff;
}
.payment-intro__icon { width: clamp(3.5rem, 5vw, 4.1rem); height: clamp(3.5rem, 5vw, 4.1rem); border-radius: 1.1rem; }
.payment-intro__icon svg { width: 72%; height: 72%; fill: none; stroke: currentColor; stroke-width: 4; stroke-linecap: round; stroke-linejoin: round; }
.payment-intro__icon .payment-intro__check-circle { fill: var(--payment-blue); stroke: var(--payment-blue); }
.payment-intro__icon .payment-intro__check { stroke: white; stroke-width: 3.5; }
.payment-intro h1 { margin: 0; color: #17233b; font-size: clamp(1.8rem, 2.8vw, 2.3rem); font-weight: 750; line-height: 1.05; letter-spacing: -.035em; }
.payment-intro p { max-width: 58rem; margin: .6rem 0 0; color: #28364e; font-size: 13px; line-height: 1.4; }
.payment-currency {
    display: flex;
    align-items: center;
    gap: .75rem;
    min-height: 3rem;
    padding: .45rem 1rem;
    border: 1px solid rgba(74, 137, 232, .24);
    border-radius: 1.35rem;
    color: #176bd5;
    background: #d8e7ff;
    box-shadow: 5px 5px 10px #c8ced9, -5px -5px 10px #fff;
    font-size: 15px;
}
.payment-currency__icon { display: grid; width: 1.6rem; height: 1.6rem; flex: 0 0 auto; place-items: center; border-radius: 50%; color: white; background: #2879eb; font-family: Georgia, serif; font-size: 1.1rem; font-weight: 700; }
.payment-grid { display: grid; grid-template-columns: .88fr 1.12fr; gap: clamp(1rem, 2vw, 1.5rem); align-items: stretch; }
.payment-card {
    min-width: 0;
    padding: clamp(.85rem, 1.6vw, 1.3rem);
    border: 1px solid rgba(255,255,255,.8);
    border-radius: 1.8rem;
    background: #e9edf5;
    box-shadow: 9px 9px 18px #c8ced9, -9px -9px 18px #fff;
}
.payment-card__icon { width: 2.9rem; height: 2.9rem; margin-bottom: .5rem; border-radius: 1.2rem; }
.payment-card__icon svg { width: 1.75rem; height: 1.75rem; fill: none; stroke: currentColor; stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round; }
.payment-card h2 { margin: 0 0 .75rem; color: #17233b; font-size: 18px; line-height: 1.2; }
.payment-card__description { margin: 0; color: #28364e; font-size: 14px; line-height: 1.4; }
.payment-card__description :deep(strong) { font-weight: 750; }
.payment-card__address { display: flex; align-items: flex-start; gap: .7rem; margin-top: .9rem; padding-top: .75rem; border-top: 1px solid #cbd2de; }
.payment-card__address svg { width: 1.15rem; height: 1.15rem; flex: 0 0 auto; fill: none; stroke: #52617a; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.payment-card__address p { margin: 0; color: #28364e; font-size: 15px; line-height: 1.4; }
.payment-subcards { display: grid; gap: .65rem; }
.payment-subcard { display: flex; align-items: flex-start; gap: .75rem; padding: .7rem; border: 1px solid rgba(255,255,255,.6); border-radius: 1.25rem; background: #e5eaf3; box-shadow: inset 3px 3px 7px #d0d6e0, inset -3px -3px 7px #fff; }
.payment-subcard__icon { width: 2rem; height: 2rem; border-radius: .8rem; }
.payment-subcard__icon svg { width: 1.2rem; height: 1.2rem; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.payment-subcard h3 { margin: 0 0 .35rem; color: #17233b; font-size: 16px; line-height: 1.25; }
.payment-subcard p { margin: 0; color: #28364e; font-size: 14px; line-height: 1.4; }
.payment-validity, .payment-warning { display: flex; align-items: center; gap: .8rem; padding: .7rem 1rem; border-radius: 1.2rem; }
.payment-validity { border: 1px solid rgba(255,255,255,.75); background: #e5eaf3; box-shadow: 6px 6px 12px #c8ced9, -6px -6px 12px #fff; }
.payment-validity__icon { width: 1.9rem; height: 1.9rem; border-radius: 50%; }
.payment-validity__icon svg { width: 1.25rem; height: 1.25rem; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.payment-validity h2, .payment-warning h2 { margin: 0; color: #17233b; font-size: 16px; }
.payment-validity p, .payment-warning p { margin: .2rem 0 0; color: #28364e; font-size: 14px; line-height: 1.4; }
.payment-warning { border: 1px solid rgba(255,255,255,.8); background: #ffedc9; box-shadow: 6px 6px 12px #c8ced9, -6px -6px 12px #fff; }
.payment-warning__icon { display: grid; width: 2.6rem; height: 2.6rem; flex: 0 0 auto; place-items: center; border-radius: 1rem; color: white; background: #f4b323; font-size: 1.25rem; font-weight: 800; line-height: 1; }
@media (max-width: 850px) { .payment-grid { grid-template-columns: 1fr; } }
@media (max-width: 540px) {
    .payment-page { gap: 1rem; padding: 1rem; }
    .payment-intro { align-items: flex-start; gap: .9rem; }
    .payment-intro__icon { width: 3.5rem; height: 3.5rem; border-radius: .9rem; }
    .payment-intro h1 { font-size: clamp(1.65rem, 7vw, 2.1rem); }
    .payment-intro p { margin-top: .45rem; font-size: .875rem; }
    .payment-currency { gap: .7rem; padding: .65rem .8rem; border-radius: 1rem; }
    .payment-currency__icon { width: 1.6rem; height: 1.6rem; font-size: 1.1rem; }
    .payment-card { padding: 1.1rem; border-radius: 1.25rem; }
    .payment-card__icon { width: 2.9rem; height: 2.9rem; border-radius: .8rem; }
    .payment-card__icon svg { width: 1.75rem; height: 1.75rem; }
    .payment-subcard { gap: .7rem; padding: .8rem; }
    .payment-subcard__icon { width: 2rem; height: 2rem; }
    .payment-subcard__icon svg { width: 1.2rem; height: 1.2rem; }
    .payment-validity, .payment-warning { align-items: flex-start; padding: .9rem; border-radius: 1rem; }
    .payment-validity__icon, .payment-warning__icon { width: 1.9rem; height: 1.9rem; }
    .payment-validity__icon svg { width: 1.25rem; height: 1.25rem; }
    .payment-warning__icon { font-size: 1.25rem; }
}
</style>
