<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { RouterLink } from 'vue-router'
import {
    getDiscountSchedule,
    type DiscountScheduleResponse,
} from '../api/prices'
import { translations, type Locale } from '../config/translations'
import { useLanguageStore } from '../stores/language'

import discountsUk from '../../../docs/CONTENT/discounts/uk.md?raw'
import discountsRu from '../../../docs/CONTENT/discounts/ru.md?raw'
import discountsEn from '../../../docs/CONTENT/discounts/en.md?raw'

const languageStore = useLanguageStore()

const discountsFiles = {
    uk: discountsUk,
    ru: discountsRu,
    en: discountsEn,
}

type HeadingTag = 'h2' | 'h3' | 'h4' | 'h5' | 'h6'

type MarkdownBlock =
    | { type: 'heading'; tag: HeadingTag; text: string }
    | { type: 'paragraph'; html: string }
    | { type: 'ordered' | 'unordered'; items: string[] }

interface ParsedDiscountContent {
    title: string
    blocks: MarkdownBlock[]
    notes: string[]
}

type ScheduleViewState =
    | { status: 'loading' }
    | { status: 'empty' }
    | { status: 'error' }
    | { status: 'loaded'; schedule: DiscountScheduleResponse }

const scheduleState = ref<ScheduleViewState>({ status: 'loading' })
let requestSequence = 0

async function loadSchedule(locale: Locale): Promise<void> {
    const currentRequest = ++requestSequence
    scheduleState.value = { status: 'loading' }

    try {
        const schedule = await getDiscountSchedule(locale)
        if (currentRequest !== requestSequence) return

        scheduleState.value = schedule.has_schedule
            ? { status: 'loaded', schedule }
            : { status: 'empty' }
    } catch {
        if (currentRequest === requestSequence) {
            scheduleState.value = { status: 'error' }
        }
    }
}

onMounted(() => {
    void loadSchedule(languageStore.locale)
})

watch(
    () => languageStore.locale,
    locale => {
        void loadSchedule(locale)
    },
)

function formatAmount(amount: string): string {
    const [integerPart, fraction] = amount.split('.')
    const groupedInteger = new Intl.NumberFormat(languageStore.locale, {
        maximumFractionDigits: 0,
    }).format(BigInt(integerPart))

    if (fraction === undefined) return groupedInteger

    const decimalSeparator = new Intl.NumberFormat(languageStore.locale)
        .formatToParts(1.1)
        .find(part => part.type === 'decimal')?.value

    if (decimalSeparator === undefined) {
        throw new Error('Locale decimal separator is unavailable')
    }

    return `${groupedInteger}${decimalSeparator}${fraction}`
}

function escapeHtml(value: string): string {
    return value
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;')
}

function formatInline(value: string): string {
    return escapeHtml(value).replace(
        /\*\*(.+?)\*\*/g,
        '<strong>$1</strong>',
    )
}

function toHeadingTag(level: number): HeadingTag {
    if (level <= 2) return 'h2'
    if (level === 3) return 'h3'
    if (level === 4) return 'h4'
    if (level === 5) return 'h5'
    return 'h6'
}

function parseMarkdown(source: string): ParsedDiscountContent {
    let title = ''
    let titleLevel: number | null = null
    const blocks: MarkdownBlock[] = []
    const notes: string[] = []
    let paragraph: string[] = []
    let listType: 'ordered' | 'unordered' | null = null
    let listItems: string[] = []
    let note: string[] = []

    const flushParagraph = () => {
        if (!paragraph.length) return

        blocks.push({
            type: 'paragraph',
            html: formatInline(paragraph.join(' ').trim()),
        })
        paragraph = []
    }

    const flushList = () => {
        if (!listType || !listItems.length) {
            listType = null
            listItems = []
            return
        }

        blocks.push({ type: listType, items: listItems })
        listType = null
        listItems = []
    }

    const flushNote = () => {
        if (!note.length) return
        notes.push(formatInline(note.join(' ').trim()))
        note = []
    }

    for (const line of source.split(/\r?\n/)) {
        const trimmed = line.trim()
        const heading = trimmed.match(/^(#{1,6})\s+(.+)$/)

        if (heading) {
            flushParagraph()
            flushList()
            flushNote()

            const level = heading[1].length
            const text = heading[2].trim()

            if (titleLevel === null) {
                title = text
                titleLevel = level
            } else {
                const normalizedLevel = Math.max(
                    2,
                    Math.min(6, level - titleLevel + 1),
                )
                blocks.push({
                    type: 'heading',
                    tag: toHeadingTag(normalizedLevel),
                    text,
                })
            }

            continue
        }

        const quote = trimmed.match(/^>\s?(.*)$/)
        if (quote) {
            flushParagraph()
            flushList()
            note.push(quote[1].trim())
            continue
        }

        const orderedItem = trimmed.match(/^\d+\.\s+(.+)$/)
        const unorderedItem = trimmed.match(/^[-*]\s+(.+)$/)
        if (orderedItem || unorderedItem) {
            flushParagraph()
            flushNote()

            const nextListType = orderedItem ? 'ordered' : 'unordered'
            if (listType && listType !== nextListType) {
                flushList()
            }

            listType = nextListType
            listItems.push(formatInline(
                (orderedItem ?? unorderedItem)![1].trim(),
            ))
            continue
        }

        if (!trimmed) {
            flushParagraph()
            flushList()
            flushNote()
            continue
        }

        flushList()
        flushNote()
        paragraph.push(trimmed)
    }

    flushParagraph()
    flushList()
    flushNote()

    return { title, blocks, notes }
}

const content = computed(() =>
    parseMarkdown(discountsFiles[languageStore.locale]),
)

const messages = computed(() => ({
    ...translations[languageStore.locale].payment,
    ...translations[languageStore.locale].discounts,
}))
</script>

<template>
    <main class="grid gap-5 bg-[#e9edf5] p-[clamp(.8rem,2vw,1.6rem)] text-[#202d45]">
        <nav
            class="flex min-h-7 flex-wrap items-center gap-2 text-[13px] text-[#53627a]"
            :aria-label="messages.breadcrumbsLabel"
        >
            <RouterLink
                to="/"
                class="inline-flex text-inherit transition-colors hover:text-[#1769aa]"
                :aria-label="messages.home"
            >
                <svg viewBox="0 0 24 24" class="h-5 w-5 fill-none stroke-current stroke-[1.8]" aria-hidden="true">
                    <path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z" />
                </svg>
            </RouterLink>
            <span aria-hidden="true" class="text-[#8490a2]">›</span>
            <span>{{ messages.information }}</span>
            <span aria-hidden="true" class="text-[#8490a2]">›</span>
            <span aria-current="page" class="font-semibold text-[#25364b]">
                {{ content.title }}
            </span>
        </nav>

        <div class="grid grid-cols-1 items-start gap-5 lg:grid-cols-2">
            <section
                aria-labelledby="discount-policy-title"
                class="grid min-w-0 gap-4 rounded-[1.6rem] border border-white/80 bg-[#e9edf5] p-[clamp(1.1rem,2vw,1.5rem)] shadow-[8px_8px_16px_#c8ced9,-8px_-8px_16px_#fff]"
            >
                <h1
                    id="discount-policy-title"
                    class="text-[clamp(1.5rem,2.3vw,1.8rem)] font-bold leading-snug text-[#17233b]"
                >
                    {{ content.title }}
                </h1>

                <div class="grid gap-3 text-[15px] leading-relaxed text-[#34435b]">
                    <template v-for="(block, index) in content.blocks" :key="index">
                        <component
                            :is="block.tag"
                            v-if="block.type === 'heading'"
                            class="text-lg font-bold leading-snug text-[#17233b]"
                        >
                            {{ block.text }}
                        </component>

                        <p
                            v-else-if="block.type === 'paragraph'"
                            v-html="block.html"
                        />

                        <ol
                            v-else-if="block.type === 'ordered'"
                            class="grid list-decimal gap-2 pl-5 marker:font-semibold marker:text-[#2678e8]"
                        >
                            <li
                                v-for="(item, itemIndex) in block.items"
                                :key="itemIndex"
                                v-html="item"
                            />
                        </ol>

                        <ul
                            v-else
                            class="grid list-disc gap-2 pl-5 marker:text-[#2678e8]"
                        >
                            <li
                                v-for="(item, itemIndex) in block.items"
                                :key="itemIndex"
                                v-html="item"
                            />
                        </ul>
                    </template>
                </div>

                <aside
                    v-for="(note, index) in content.notes"
                    :key="index"
                    role="note"
                    class="rounded-xl border border-[#cbd8e9] bg-[#e5ecf6] px-4 py-3 text-sm leading-relaxed text-[#34435b]"
                    v-html="note"
                />
            </section>

            <section
                aria-labelledby="discount-schedule-title"
                class="grid min-w-0 gap-4 rounded-[1.6rem] border border-white/80 bg-[#e9edf5] p-[clamp(1.1rem,2vw,1.5rem)] shadow-[8px_8px_16px_#c8ced9,-8px_-8px_16px_#fff]"
            >
                <h2
                    id="discount-schedule-title"
                    class="text-xl font-bold leading-snug text-[#17233b]"
                >
                    {{ messages.scheduleTitle }}
                </h2>

                <div
                    v-if="scheduleState.status === 'loading'"
                    role="status"
                    class="flex items-center gap-3 rounded-xl bg-[#e5ecf6] px-4 py-3 text-sm text-[#53627a]"
                >
                    <span
                        class="h-5 w-5 animate-spin rounded-full border-2 border-[#c4d2e6] border-t-[#2678e8]"
                        aria-hidden="true"
                    />
                    <span>{{ messages.loading }}</span>
                </div>

                <div
                    v-else-if="scheduleState.status === 'error'"
                    role="alert"
                    class="grid justify-items-start gap-3 rounded-xl border border-[#efc5c5] bg-[#fff0f0] px-4 py-3 text-sm leading-relaxed text-[#8e2f2f]"
                >
                    <p>{{ messages.apiError }}</p>
                    <button
                        type="button"
                        class="min-h-[33.6px] rounded-lg bg-[#e9edf5] px-4 font-semibold text-[#25364b] shadow-[4px_4px_8px_#c8ced9,-4px_-4px_8px_#fff] transition-colors hover:text-[#1769aa] focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#2678e8]"
                        @click="loadSchedule(languageStore.locale)"
                    >
                        {{ messages.retry }}
                    </button>
                </div>

                <p
                    v-else-if="scheduleState.status === 'empty'"
                    role="status"
                    class="rounded-xl bg-[#e5ecf6] px-4 py-3 text-sm leading-relaxed text-[#53627a]"
                >
                    {{ messages.noSchedule }}
                </p>

                <template v-else>
                    <h3
                        v-if="scheduleState.schedule.name"
                        class="text-base font-semibold leading-snug text-[#25364b]"
                    >
                        {{ scheduleState.schedule.name }}
                    </h3>

                    <div class="overflow-x-auto rounded-xl shadow-[inset_3px_3px_7px_#d0d6e0,inset_-3px_-3px_7px_#fff]">
                        <table class="w-full min-w-[19rem] border-collapse text-left text-sm">
                            <thead class="text-[#25364b]">
                                <tr>
                                    <th scope="col" class="px-4 py-3 font-bold">
                                        {{ messages.amountHeader }}
                                    </th>
                                    <th scope="col" class="px-4 py-3 font-bold">
                                        {{ messages.discountHeader }}
                                    </th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr
                                    v-for="(tier, index) in scheduleState.schedule.tiers"
                                    :key="`${tier.min_order_amount}-${index}`"
                                    class="border-t border-[#cbd2de] text-[#34435b]"
                                >
                                    <td class="px-4 py-3">
                                        <template v-if="tier.max_order_amount === null">
                                            {{ formatAmount(tier.min_order_amount) }} {{ messages.andAbove }}
                                        </template>
                                        <template v-else>
                                            {{ formatAmount(tier.min_order_amount) }} – {{ formatAmount(tier.max_order_amount) }}
                                        </template>
                                    </td>
                                    <td class="px-4 py-3 font-semibold text-[#25364b]">
                                        {{ formatAmount(tier.discount_percent) }}%
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>

                    <p
                        v-if="scheduleState.schedule.note.trim()"
                        role="note"
                        class="rounded-xl border border-[#cbd8e9] bg-[#e5ecf6] px-4 py-3 text-sm leading-relaxed text-[#34435b]"
                    >
                        {{ scheduleState.schedule.note }}
                    </p>
                </template>
            </section>
        </div>
    </main>
</template>
