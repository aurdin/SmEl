<script setup lang="ts">
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { translations } from '../config/translations'
import { useLanguageStore } from '../stores/language'

const languageStore = useLanguageStore()
const messages = computed(() => translations[languageStore.locale].payment)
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
    gap: clamp(1.15rem, 2.2vw, 1.8rem);
    padding: clamp(1.1rem, 3vw, 2.6rem);
    color: var(--payment-ink);
    background: var(--payment-bg);
}
.payment-breadcrumbs {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: .8rem;
    min-height: 2rem;
    color: #34435b;
    font-size: .92rem;
}
.payment-breadcrumbs a { display: inline-flex; color: inherit; }
.payment-breadcrumbs svg { width: 1.25rem; height: 1.25rem; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.payment-breadcrumbs__separator { color: #8490a2; font-size: 1.25rem; }
.payment-intro { display: flex; align-items: center; gap: clamp(1.2rem, 3vw, 2.4rem); padding: .25rem .4rem .5rem; }
.payment-intro__icon, .payment-card__icon, .payment-subcard__icon, .payment-validity__icon {
    display: grid;
    flex: 0 0 auto;
    place-items: center;
    color: #34435f;
    background: #e9edf5;
    box-shadow: 7px 7px 14px #c8ced9, -7px -7px 14px #fff;
}
.payment-intro__icon { width: clamp(6rem, 12vw, 9rem); height: clamp(6rem, 12vw, 9rem); border-radius: 1.8rem; }
.payment-intro__icon svg { width: 72%; height: 72%; fill: none; stroke: currentColor; stroke-width: 4; stroke-linecap: round; stroke-linejoin: round; }
.payment-intro__icon .payment-intro__check-circle { fill: var(--payment-blue); stroke: var(--payment-blue); }
.payment-intro__icon .payment-intro__check { stroke: white; stroke-width: 3.5; }
.payment-intro h1 { margin: 0; color: #17233b; font-size: clamp(2.15rem, 4.8vw, 3.65rem); font-weight: 750; line-height: 1.05; letter-spacing: -.035em; }
.payment-intro p { max-width: 58rem; margin: .8rem 0 0; color: #28364e; font-size: clamp(1rem, 1.7vw, 1.35rem); line-height: 1.5; }
.payment-currency {
    display: flex;
    align-items: center;
    gap: 1rem;
    min-height: 4.1rem;
    padding: .7rem 1.5rem;
    border: 1px solid rgba(74, 137, 232, .24);
    border-radius: 1.35rem;
    color: #176bd5;
    background: #d8e7ff;
    box-shadow: 5px 5px 10px #c8ced9, -5px -5px 10px #fff;
    font-size: clamp(1rem, 1.6vw, 1.25rem);
}
.payment-currency__icon { display: grid; width: 2.5rem; height: 2.5rem; flex: 0 0 auto; place-items: center; border-radius: 50%; color: white; background: #2879eb; font-family: Georgia, serif; font-size: 1.7rem; font-weight: 700; }
.payment-grid { display: grid; grid-template-columns: .88fr 1.12fr; gap: clamp(1rem, 2vw, 1.5rem); align-items: stretch; }
.payment-card {
    min-width: 0;
    padding: clamp(1.2rem, 2.5vw, 2rem);
    border: 1px solid rgba(255,255,255,.8);
    border-radius: 1.8rem;
    background: #e9edf5;
    box-shadow: 9px 9px 18px #c8ced9, -9px -9px 18px #fff;
}
.payment-card__icon { width: 6rem; height: 6rem; margin-bottom: 1rem; border-radius: 1.45rem; }
.payment-card__icon svg { width: 3.5rem; height: 3.5rem; fill: none; stroke: currentColor; stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round; }
.payment-card h2 { margin: 0 0 1rem; color: #17233b; font-size: clamp(1.35rem, 2.2vw, 1.8rem); line-height: 1.2; }
.payment-card__description { margin: 0; color: #28364e; font-size: clamp(1rem, 1.5vw, 1.2rem); line-height: 1.55; }
.payment-card__description :deep(strong) { font-weight: 750; }
.payment-card__address { display: flex; align-items: flex-start; gap: .9rem; margin-top: 1.6rem; padding-top: 1.35rem; border-top: 1px solid #cbd2de; }
.payment-card__address svg { width: 1.8rem; height: 1.8rem; flex: 0 0 auto; fill: none; stroke: #52617a; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.payment-card__address p { margin: 0; color: #28364e; font-size: clamp(1.05rem, 1.6vw, 1.25rem); line-height: 1.45; }
.payment-subcards { display: grid; gap: .8rem; }
.payment-subcard { display: flex; align-items: flex-start; gap: .9rem; padding: 1rem; border: 1px solid rgba(255,255,255,.6); border-radius: 1.25rem; background: #e5eaf3; box-shadow: inset 3px 3px 7px #d0d6e0, inset -3px -3px 7px #fff; }
.payment-subcard__icon { width: 3.5rem; height: 3.5rem; border-radius: .9rem; }
.payment-subcard__icon svg { width: 2rem; height: 2rem; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.payment-subcard h3 { margin: 0 0 .35rem; color: #17233b; font-size: clamp(1.05rem, 1.6vw, 1.3rem); line-height: 1.25; }
.payment-subcard p { margin: 0; color: #28364e; font-size: clamp(.92rem, 1.25vw, 1.05rem); line-height: 1.42; }
.payment-validity, .payment-warning { display: flex; align-items: center; gap: 1rem; padding: 1rem 1.5rem; border-radius: 1.35rem; }
.payment-validity { border: 1px solid rgba(255,255,255,.75); background: #e5eaf3; box-shadow: 6px 6px 12px #c8ced9, -6px -6px 12px #fff; }
.payment-validity__icon { width: 3.6rem; height: 3.6rem; border-radius: 50%; }
.payment-validity__icon svg { width: 2.5rem; height: 2.5rem; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.payment-validity h2, .payment-warning h2 { margin: 0; color: #17233b; font-size: clamp(1.1rem, 1.7vw, 1.4rem); }
.payment-validity p, .payment-warning p { margin: .2rem 0 0; color: #28364e; font-size: clamp(.95rem, 1.4vw, 1.15rem); line-height: 1.45; }
.payment-warning { border: 1px solid rgba(255,255,255,.8); background: #ffedc9; box-shadow: 6px 6px 12px #c8ced9, -6px -6px 12px #fff; }
.payment-warning__icon { display: grid; width: 3.6rem; height: 3.6rem; flex: 0 0 auto; place-items: center; border-radius: 1rem; color: white; background: #f4b323; font-size: 2.4rem; font-weight: 800; line-height: 1; }
@media (max-width: 850px) { .payment-grid { grid-template-columns: 1fr; } }
@media (max-width: 540px) {
    .payment-page { gap: 1rem; padding: 1rem; }
    .payment-intro { align-items: flex-start; gap: .9rem; }
    .payment-intro__icon { width: 4.5rem; height: 4.5rem; border-radius: 1.1rem; }
    .payment-intro h1 { font-size: clamp(1.8rem, 8vw, 2.4rem); }
    .payment-intro p { margin-top: .5rem; font-size: .95rem; }
    .payment-currency { gap: .7rem; padding: .65rem .8rem; border-radius: 1rem; }
    .payment-currency__icon { width: 2.1rem; height: 2.1rem; }
    .payment-card { padding: 1.1rem; border-radius: 1.25rem; }
    .payment-card__icon { width: 4.5rem; height: 4.5rem; border-radius: 1.1rem; }
    .payment-card__icon svg { width: 2.7rem; height: 2.7rem; }
    .payment-subcard { gap: .7rem; padding: .8rem; }
    .payment-subcard__icon { width: 2.8rem; height: 2.8rem; }
    .payment-validity, .payment-warning { align-items: flex-start; padding: .9rem; border-radius: 1rem; }
    .payment-validity__icon, .payment-warning__icon { width: 2.8rem; height: 2.8rem; }
    .payment-validity__icon svg { width: 2rem; height: 2rem; }
    .payment-warning__icon { font-size: 1.9rem; }
}
</style>
