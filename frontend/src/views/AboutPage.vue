<script setup lang="ts">
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { translations } from '../config/translations'
import { useLanguageStore } from '../stores/language'

import aboutUk from '../../../docs/CONTENT/about/uk.md?raw'
import aboutEn from '../../../docs/CONTENT/about/en.md?raw'
import aboutRu from '../../../docs/CONTENT/about/ru.md?raw'

const languageStore = useLanguageStore()

const aboutFiles = {
    uk: aboutUk,
    en: aboutEn,
    ru: aboutRu,
}

interface AboutParagraph {
    text: string
    html: string
}

interface AboutSection {
    title: string
    paragraphs: AboutParagraph[]
}

function escapeHtml(value: string): string {
    return value
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;')
}

interface ParsedAboutContent {
    title: string
    intro: AboutParagraph | null
    sections: AboutSection[]
}

function parseMarkdown(source: string): ParsedAboutContent {
    let title = ''

    const sections: AboutSection[] = []
    let intro: AboutParagraph | null = null
    let currentSection: AboutSection | null = null
    let paragraph: string[] = []

    const flushParagraph = () => {
        if (!paragraph.length) return

        const text = paragraph.join(' ').trim()
        const html = escapeHtml(text).replace(
            /\*\*(.+?)\*\*/g,
            '<strong>$1</strong>',
        )

        const block = { text, html }

        if (currentSection) {
            currentSection.paragraphs.push(block)
        } else if (!intro) {
            intro = block
        }

        paragraph = []
    }

    for (const line of source.split(/\r?\n/)) {
        const heading = line.match(/^(#{1,2})\s+(.+)$/)

        if (heading) {
            flushParagraph()

            if (heading[1].length === 1) {
                title = heading[2].trim()
            } else {
                currentSection = {
                    title: heading[2].trim(),
                    paragraphs: [],
                }
                sections.push(currentSection)
            }
        } else if (line.trim()) {
            paragraph.push(line.trim())
        } else {
            flushParagraph()
        }
    }

    flushParagraph()

    return { title, intro, sections }
}

const content = computed(() =>
    parseMarkdown(aboutFiles[languageStore.locale]),
)

const messages = computed(() =>
    translations[languageStore.locale].payment,
)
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

        <header
            class="relative flex flex-col items-start gap-5 overflow-hidden rounded-[1.8rem] border border-white/80 bg-[#e9edf5] p-[clamp(1.2rem,3vw,2.2rem)] shadow-[9px_9px_18px_#c8ced9,-9px_-9px_18px_#fff] sm:flex-row sm:items-center"
        >
            <span class="grid h-18 w-18 shrink-0 place-items-center rounded-[1.3rem] bg-[#e9edf5] text-[#2678e8] shadow-[7px_7px_14px_#c8ced9,-7px_-7px_14px_#fff]">
                <svg viewBox="0 0 64 64" class="h-12 w-12 fill-none stroke-current stroke-[2.5] stroke-linecap-round stroke-linejoin-round" aria-hidden="true">
                    <circle cx="32" cy="32" r="23" />
                    <path d="M9 32h46M32 9a36 36 0 0 1 0 46M32 9a36 36 0 0 0 0 46" />
                    <circle cx="32" cy="32" r="8" class="fill-[#2678e8] stroke-[#2678e8]" />
                </svg>
            </span>

            <div class="min-w-0">
                <h1 class="text-[clamp(1.8rem,3vw,2.5rem)] font-extrabold leading-tight tracking-tight text-[#17233b]">
                    {{ content.title }}
                </h1>

                <p
                    v-if="content.intro"
                    class="mt-3 max-w-4xl text-[15px] leading-relaxed text-[#34435b]"
                    v-html="content.intro.html"
                />
            </div>
        </header>

        <section class="grid grid-cols-1 gap-5 md:grid-cols-2 xl:grid-cols-3">
            <article
                v-for="(section, index) in content.sections"
                :key="section.title"
                class="group flex min-w-0 flex-col gap-4 rounded-[1.6rem] border border-white/80 bg-[#e9edf5] p-[clamp(1.1rem,2vw,1.5rem)] shadow-[8px_8px_16px_#c8ced9,-8px_-8px_16px_#fff] transition-transform duration-200 hover:-translate-y-1"
                :class="index === 0 ? 'xl:col-span-1' : ''"
            >
                <div class="flex items-center gap-3">
                    <span
                        class="grid h-11 w-11 shrink-0 place-items-center rounded-xl bg-[#e9edf5] text-[#2678e8] shadow-[inset_3px_3px_6px_#c8ced9,inset_-3px_-3px_6px_#fff]"
                    >
                        <svg
                            v-if="index === 0"
                            viewBox="0 0 24 24"
                            class="h-6 w-6 fill-none stroke-current stroke-[1.8] stroke-linecap-round stroke-linejoin-round"
                            aria-hidden="true"
                        >
                            <path d="M12 3 3 8l9 5 9-5-9-5ZM3 12l9 5 9-5M3 16l9 5 9-5" />
                        </svg>

                        <svg
                            v-else-if="index === 1"
                            viewBox="0 0 24 24"
                            class="h-6 w-6 fill-none stroke-current stroke-[1.8] stroke-linecap-round stroke-linejoin-round"
                            aria-hidden="true"
                        >
                            <path d="M3 10h18M5 10v10m5-10v10m4-10v10m5-10v10M3 21h18M12 3 3 8h18l-9-5Z" />
                        </svg>

                        <svg
                            v-else
                            viewBox="0 0 24 24"
                            class="h-6 w-6 fill-none stroke-current stroke-[1.8] stroke-linecap-round stroke-linejoin-round"
                            aria-hidden="true"
                        >
                            <circle cx="12" cy="12" r="9" />
                            <path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0 18" />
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
                    <p
                        v-for="(paragraph, paragraphIndex) in section.paragraphs"
                        :key="paragraphIndex"
                        v-html="paragraph.html"
                    />
                </div>
            </article>
        </section>

    </main>
</template>
