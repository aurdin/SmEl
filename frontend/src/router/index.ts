import { createRouter, createWebHistory } from 'vue-router'
import ShopLayout from '../layouts/ShopLayout.vue'
import CatalogPage from '../views/CatalogPage.vue'
import HomePage from '../views/HomePage.vue'
import ProductPage from '../views/ProductPage.vue'
import PaymentPage from '../views/PaymentPage.vue'
import AboutPage from '../views/AboutPage.vue'
import DeliveryPage from '../views/DeliveryPage.vue'
import DiscountsPage from '../views/DiscountsPage.vue'

const router = createRouter({
    history: createWebHistory(),

    routes: [
        {
            path: '/main',
            redirect: { name: 'home' },
        },
        {
            path: '/',
            component: ShopLayout,
            children: [
                {
                    path: '',
                    name: 'home',
                    component: HomePage,
                },
                {
                    path: 'catalog',
                    name: 'catalog',
                    component: CatalogPage,
                },
                {
                    path: 'payment',
                    name: 'payment',
                    component: PaymentPage,
                },
                {
                    path: 'delivery',
                    name: 'delivery',
                    component: DeliveryPage,
                },
                {
                    path: 'catalog/products/:business_code',
                    name: 'product',
                    component: ProductPage,
                },
                {
                    path: 'about',
                    name: 'about',
                    component: AboutPage,
                },
                {
                    path: 'discounts',
                    name: 'discounts',
                    component: DiscountsPage,
                },
            ],
        },
    ],
})

export default router
