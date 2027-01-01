import apiClient from './client'
import type { Locale } from '../config/translations'

export interface CurrentPrice {
    article: string
    amount: string
    currency: string
    price_id: number | null
}

export interface DiscountTier {
    min_order_amount: string
    max_order_amount: string | null
    discount_percent: string
}

export interface DiscountScheduleResponse {
    has_schedule: boolean
    name: string | null
    note: string
    tiers: DiscountTier[]
}

export const getCurrentPrice = async (article: string) => {
    const response = await apiClient.get<CurrentPrice>('/prices/current/', {
        params: { article },
    })

    return response.data
}

export const getDiscountSchedule = async (locale: Locale) => {
    const response = await apiClient.get<DiscountScheduleResponse>(
        '/prices/discount-schedule/',
        {
            headers: {
                'Accept-Language': locale,
            },
        },
    )

    return response.data
}
