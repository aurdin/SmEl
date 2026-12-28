<script setup lang="ts">
import { computed } from 'vue'
import { translations } from '../config/translations'
import { useLanguageStore } from '../stores/language'

const languageStore = useLanguageStore()
const messages = computed(() => translations[languageStore.locale].payment)
</script>

<template>
    <main class="payment-page">
        <header class="payment-page__intro">
            <span class="payment-page__icon" aria-hidden="true">
                <svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2" /><path d="M3 10h18M7 15h3" /></svg>
            </span>
            <div>
                <h1>{{ messages.title }}</h1>
                <p>{{ messages.intro }}</p>
            </div>
        </header>

        <div class="payment-page__grid">
            <section class="payment-panel" aria-labelledby="individuals-title">
                <div class="payment-panel__heading">
                    <span class="payment-panel__heading-icon" aria-hidden="true">
                        <svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4" /><path d="M4 21v-2a8 8 0 0 1 16 0v2z" /></svg>
                    </span>
                    <div>
                        <h2 id="individuals-title">{{ messages.individuals }}</h2>
                        <p>{{ messages.individualsIntro }}</p>
                    </div>
                </div>

                <div class="payment-methods">
                    <article class="payment-method">
                        <span class="payment-method__icon" aria-hidden="true">
                            <svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2" /><path d="M3 10h18M7 15h3" /></svg>
                        </span>
                        <div><h3>{{ messages.bankCard }}</h3><p>{{ messages.bankCardDescription }}</p></div>
                    </article>
                    <article class="payment-method">
                        <span class="payment-method__icon" aria-hidden="true">
                            <svg viewBox="0 0 24 24"><path d="M12 2v20M17 6H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6" /></svg>
                        </span>
                        <div><h3>{{ messages.cash }}</h3><p>{{ messages.cashDescription }}</p></div>
                    </article>
                    <article class="payment-method">
                        <span class="payment-method__icon" aria-hidden="true">
                            <svg viewBox="0 0 24 24"><path d="M3 10h18M5 10V7l7-4 7 4v3M6 10v9m4-9v9m4-9v9m4-9v9M3 21h18" /></svg>
                        </span>
                        <div><h3>{{ messages.bankTransfer }}</h3><p>{{ messages.bankTransferDescription }}</p></div>
                    </article>
                </div>
            </section>

            <section class="payment-panel" aria-labelledby="businesses-title">
                <div class="payment-panel__heading">
                    <span class="payment-panel__heading-icon" aria-hidden="true">
                        <svg viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="14" rx="2" /><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2m-6 5h4" /></svg>
                    </span>
                    <div>
                        <h2 id="businesses-title">{{ messages.businesses }}</h2>
                        <p>{{ messages.businessesIntro }}</p>
                    </div>
                </div>

                <div class="payment-methods">
                    <article class="payment-method">
                        <span class="payment-method__icon" aria-hidden="true">
                            <svg viewBox="0 0 24 24"><path d="M6 2h9l5 5v15H6zM14 2v6h6M9 13h8m-8 4h8" /></svg>
                        </span>
                        <div><h3>{{ messages.invoice }}</h3><p>{{ messages.invoiceDescription }}</p></div>
                    </article>
                    <article class="payment-method">
                        <span class="payment-method__icon" aria-hidden="true">
                            <svg viewBox="0 0 24 24"><path d="M12 2v20M17 6H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6" /></svg>
                        </span>
                        <div><h3>{{ messages.vat }}</h3><p>{{ messages.vatDescription }}</p></div>
                    </article>
                    <article class="payment-method">
                        <span class="payment-method__icon" aria-hidden="true">
                            <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></svg>
                        </span>
                        <div><h3>{{ messages.flexible }}</h3><p>{{ messages.deferred }} {{ messages.partialPrepayment }}</p></div>
                    </article>
                </div>
                <p class="payment-panel__note">{{ messages.termsNote }}</p>
            </section>
        </div>

        <aside class="payment-address">
            <span class="payment-address__icon" aria-hidden="true">
                <svg viewBox="0 0 24 24"><path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z" /><circle cx="12" cy="10" r="2.5" /></svg>
            </span>
            <div><h2>{{ messages.office }}</h2><p>{{ messages.officeAddress }}</p></div>
        </aside>
    </main>
</template>

<style scoped>
.payment-page {
    display: grid;
    gap: clamp(1.5rem, 3vw, 2.5rem);
    padding: clamp(1.25rem, 3vw, 2.75rem);
    color: #25364b;
}
.payment-page__intro {
    display: flex;
    align-items: center;
    gap: clamp(1rem, 2.5vw, 2rem);
    padding: clamp(.5rem, 1.5vw, 1rem);
}
.payment-page__icon, .payment-panel__heading-icon, .payment-method__icon, .payment-address__icon {
    display: grid;
    flex: 0 0 auto;
    place-items: center;
    color: #1769aa;
    background: #e9eef5;
    box-shadow: 6px 6px 12px #c7cdd4, -6px -6px 12px #fff;
}
.payment-page__icon {
    width: clamp(4rem, 7vw, 5.5rem);
    height: clamp(4rem, 7vw, 5.5rem);
    border-radius: 1.35rem;
}
.payment-page svg { width: 2rem; height: 2rem; fill: none; stroke: currentColor; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
.payment-page__icon svg { width: 2.6rem; height: 2.6rem; }
.payment-page h1 { margin: 0; color: #172235; font-size: clamp(2rem, 4vw, 3.25rem); line-height: 1.1; }
.payment-page__intro p { margin: .55rem 0 0; color: #58677d; font-size: clamp(1rem, 1.7vw, 1.25rem); }
.payment-page__grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: clamp(1rem, 2vw, 1.75rem); align-items: stretch; }
.payment-panel {
    min-width: 0;
    padding: clamp(1.1rem, 2.3vw, 2rem);
    border-radius: 1.5rem;
    background: #e9eef5;
    box-shadow: 9px 9px 18px #c7cdd4, -9px -9px 18px #fff;
}
.payment-panel__heading { display: flex; align-items: center; gap: 1rem; padding-bottom: 1.2rem; border-bottom: 1px solid #cbd3df; }
.payment-panel__heading-icon { width: 4rem; height: 4rem; border-radius: 1rem; }
.payment-panel__heading h2 { margin: 0; color: #172235; font-size: clamp(1.25rem, 2vw, 1.65rem); line-height: 1.2; }
.payment-panel__heading p { margin: .35rem 0 0; color: #68778c; font-size: .92rem; }
.payment-methods { display: grid; gap: .9rem; padding-top: 1.2rem; }
.payment-method {
    display: flex;
    align-items: center;
    gap: 1rem;
    min-height: 6.2rem;
    padding: 1rem;
    border-radius: 1.1rem;
    background: #e9eef5;
    box-shadow: 5px 5px 10px #c7cdd4, -5px -5px 10px #fff;
}
.payment-method__icon { width: 3.5rem; height: 3.5rem; border-radius: .9rem; }
.payment-method__icon svg { width: 1.8rem; height: 1.8rem; }
.payment-method h3 { margin: 0; color: #25364b; font-size: 1.05rem; line-height: 1.3; }
.payment-method p { margin: .35rem 0 0; color: #68778c; font-size: .9rem; line-height: 1.45; }
.payment-panel__note { margin: 1rem 0 0; color: #68778c; font-size: .88rem; line-height: 1.5; }
.payment-address {
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 1.1rem 1.5rem;
    border-radius: 1.25rem;
    background: #e9eef5;
    box-shadow: 6px 6px 12px #c7cdd4, -6px -6px 12px #fff;
}
.payment-address__icon { width: 3rem; height: 3rem; border-radius: 50%; }
.payment-address h2 { margin: 0; font-size: 1rem; color: #68778c; }
.payment-address p { margin: .25rem 0 0; font-size: 1.05rem; font-weight: 650; color: #25364b; }
@media (max-width: 900px) { .payment-page__grid { grid-template-columns: 1fr; } }
@media (max-width: 520px) {
    .payment-page { padding: 1rem; }
    .payment-page__intro { align-items: flex-start; }
    .payment-panel { padding: 1rem; border-radius: 1.1rem; }
    .payment-panel__heading-icon { width: 3.2rem; height: 3.2rem; }
    .payment-method { align-items: flex-start; padding: .85rem; }
    .payment-method__icon { width: 2.8rem; height: 2.8rem; }
    .payment-address { align-items: flex-start; padding: 1rem; }
}
</style>
