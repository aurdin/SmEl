<script setup lang="ts">
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { translations } from '../config/translations'
import { useLanguageStore } from '../stores/language'

import deliveryUk from '../../../docs/CONTENT/delivery/uk.md?raw'
import deliveryEn from '../../../docs/CONTENT/delivery/en.md?raw'
import deliveryRu from '../../../docs/CONTENT/delivery/ru.md?raw'

const languageStore = useLanguageStore()

const deliveryFiles = {
    uk: deliveryUk,
    en: deliveryEn,
    ru: deliveryRu,
}

interface DeliveryBlock {
    type: 'paragraph' | 'ordered' | 'unordered'
    html?: string
    items?: string[]
}

interface DeliverySection {
    title: string
    blocks: DeliveryBlock[]
}

interface ParsedDeliveryContent {
    title: string
    intro: string[]
    sections: DeliverySection[]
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

function parseMarkdown(source: string): ParsedDeliveryContent {
    let title = ''

    const intro: string[] = []
    const sections: DeliverySection[] = []

    let currentSection: DeliverySection | null = null
    let paragraph: string[] = []
    let listType: 'ordered' | 'unordered' | null = null
    let listItems: string[] = []

    const addBlock = (block: DeliveryBlock) => {
        if (currentSection) {
            currentSection.blocks.push(block)
        } else if (block.type === 'paragraph' && block.html) {
            intro.push(block.html)
        }
    }

    const flushParagraph = () => {
        if (!paragraph.length) return

        const text = paragraph.join(' ').trim()

        addBlock({
            type: 'paragraph',
            html: formatInline(text),
        })

        paragraph = []
    }

    const flushList = () => {
        if (!listType || !listItems.length) {
            listType = null
            listItems = []
            return
        }

        addBlock({
            type: listType,
            items: [...listItems],
        })

        listType = null
        listItems = []
    }

    for (const line of source.split(/\r?\n/)) {
        const trimmed = line.trim()

        const heading = trimmed.match(/^(#{1,2})\s+(.+)$/)

        if (heading) {
            flushParagraph()
            flushList()

            if (heading[1].length === 1) {
                title = heading[2].trim()
            } else {
                currentSection = {
                    title: heading[2].trim(),
                    blocks: [],
                }

                sections.push(currentSection)
            }

            continue
        }

        if (!trimmed) {
            flushParagraph()
            flushList()
            continue
        }

        const orderedItem = trimmed.match(/^\d+\.\s+(.+)$/)
        const unorderedItem = trimmed.match(/^[-*]\s+(.+)$/)

        if (orderedItem || unorderedItem) {
            flushParagraph()

            const nextType = orderedItem ? 'ordered' : 'unordered'

            if (listType && listType !== nextType) {
                flushList()
            }

            listType = nextType
            listItems.push(formatInline(
                (orderedItem ?? unorderedItem)![1],
            ))

            continue
        }

        flushList()
        paragraph.push(trimmed)
    }

    flushParagraph()
    flushList()

    return {
        title,
        intro,
        sections,
    }
}

const content = computed(() =>
    parseMarkdown(deliveryFiles[languageStore.locale]),
)

const messages = computed(() =>
    translations[languageStore.locale].payment,
)
</script>

<template>
    <main class="grid gap-5 bg-[#e9edf5] p-[clamp(.8rem,2vw,1.6rem)] text-[#202d45]">

        <nav class="flex min-h-7 flex-wrap items-center gap-2 text-[13px] text-[#53627a]"
            :aria-label="messages.breadcrumbsLabel">
            <RouterLink to="/" class="inline-flex text-inherit transition-colors hover:text-[#1769aa]"
                :aria-label="messages.home">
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

        <header
            class="relative flex flex-col items-start gap-5 overflow-hidden rounded-[1.8rem] border border-white/80 bg-[#e9edf5] p-[clamp(1.2rem,3vw,2.2rem)] shadow-[9px_9px_18px_#c8ced9,-9px_-9px_18px_#fff] sm:flex-row sm:items-center">
            <span
                class="grid h-18 w-18 shrink-0 place-items-center rounded-[1.3rem] bg-[#e9edf5] text-[#2678e8] shadow-[7px_7px_14px_#c8ced9,-7px_-7px_14px_#fff]">
                <svg viewBox="0 0 64 64"
                    class="h-12 w-12 fill-none stroke-current stroke-[2.5] stroke-linecap-round stroke-linejoin-round"
                    aria-hidden="true">
                    <path d="M8 19h31v27H8zM39 28h9l9 10v8H39z" />
                    <circle cx="19" cy="48" r="5" />
                    <circle cx="47" cy="48" r="5" />
                    <path d="M14 27h18M14 34h12" />
                </svg>
            </span>

            <div class="min-w-0">
                <h1 class="text-[clamp(1.8rem,3vw,2.5rem)] font-extrabold leading-tight tracking-tight text-[#17233b]">
                    {{ content.title }}
                </h1>

                <p v-for="(paragraph, index) in content.intro" :key="index"
                    class="mt-3 max-w-4xl text-[15px] leading-relaxed text-[#34435b]" v-html="paragraph" />
            </div>
        </header>

        <section class="grid grid-cols-1 gap-5 md:grid-cols-2 xl:grid-cols-2">
            <article v-for="(section, index) in content.sections" :key="section.title"
                class="flex min-w-0 flex-col gap-4 rounded-[1.6rem] border border-white/80 bg-[#e9edf5] p-[clamp(1.1rem,2vw,1.5rem)] shadow-[8px_8px_16px_#c8ced9,-8px_-8px_16px_#fff] transition-transform duration-200 hover:-translate-y-1">
                <div class="flex items-center gap-3">
                    <span
                        class="grid h-11 w-11 shrink-0 place-items-center rounded-xl bg-[#e9edf5] text-[#2678e8] shadow-[inset_3px_3px_6px_#c8ced9,inset_-3px_-3px_6px_#fff]">
                        <svg v-if="index === 0" viewBox="0 0 24 24"
                            class="h-6 w-6 fill-none stroke-current stroke-[1.8] stroke-linecap-round stroke-linejoin-round"
                            aria-hidden="true">
                            <path d="M3 7h12v11H3zM15 10h4l3 4v4h-7z" />
                            <circle cx="7" cy="19" r="1.5" />
                            <circle cx="18" cy="19" r="1.5" />
                        </svg>

                        <svg v-else-if="index === 1" viewBox="0 0 24 24"
                            class="h-6 w-6 fill-none stroke-current stroke-[1.8] stroke-linecap-round stroke-linejoin-round"
                            aria-hidden="true">
                            <path d="M3 10h18M5 10v10m5-10v10m4-10v10m5-10v10M3 21h18M12 3 3 8h18l-9-5Z" />
                        </svg>

                        <svg v-else-if="index === 2" viewBox="0 0 24 24"
                            class="h-6 w-6 fill-none stroke-current stroke-[1.8] stroke-linecap-round stroke-linejoin-round"
                            aria-hidden="true">
                            <circle cx="12" cy="12" r="9" />
                            <path d="M12 7v5l3 2" />
                        </svg>

                        <svg v-else viewBox="0 0 24 24"
                            class="h-6 w-6 fill-none stroke-current stroke-[1.8] stroke-linecap-round stroke-linejoin-round"
                            aria-hidden="true">
                            <path d="M4 4h16v16H4zM8 9h8M8 13h8M8 17h5" />
                        </svg>
                    </span>

                    <span class="text-[11px] font-bold uppercase tracking-[.12em] text-[#8490a2]">
                        0{{ index + 1 }}
                    </span>
                </div>

                <h2 class="text-lg font-bold leading-snug text-[#17233b]">
                    {{ section.title }}
                </h2>

                <div class="grid gap-3 text-sm leading-relaxed text-[#34435b]">
                    <template v-for="(block, blockIndex) in section.blocks" :key="blockIndex">
                        <p v-if="block.type === 'paragraph'" v-html="block.html" />

                        <ol v-else-if="block.type === 'ordered'"
                            class="grid list-decimal gap-2 pl-5 marker:font-semibold marker:text-[#2678e8]">
                            <li v-for="(item, itemIndex) in block.items" :key="itemIndex" v-html="item" />
                        </ol>

                        <ul v-else class="grid list-disc gap-2 pl-5 marker:text-[#2678e8]">
                            <li v-for="(item, itemIndex) in block.items" :key="itemIndex" v-html="item" />
                        </ul>
                    </template>
                </div>
            </article>
        </section>

    </main>
</template>
