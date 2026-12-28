import { createRouter, createWebHistory } from 'vue-router'
import ShopLayout from '../layouts/ShopLayout.vue'
import CatalogPage from '../views/CatalogPage.vue'
import HomePage from '../views/HomePage.vue'
import ProductPage from '../views/ProductPage.vue'
import PaymentPage from '../views/PaymentPage.vue'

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
                    path: 'catalog/products/:business_code',
                    name: 'product',
                    component: ProductPage,
                },
            ],
        },
    ],
})

export default router
