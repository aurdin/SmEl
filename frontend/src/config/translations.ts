export type Locale = 'en' | 'uk' | 'ru'

interface TranslationMessages {
    header: {
        homeLinkAria: string
        logoAlt: string
        searchProducts: string
        find: string
        account: string
        favorites: string
        cart: string
        language: string
        changeLanguage: string
        openMenu: string
        closeMenu: string
        menu: string
        primaryNavigation: string
    }
    navigation: {
        shopSections: string
        home: string
        catalog: string
        offers: string
        discounts: string
        payment: string
        delivery: string
        aboutCompany: string
    }
    home: {
        customerLinksAria: string
        guarantees: string
        certificates: string
        consultations: string
        aboutStore: string
        interiorTitle: string
        interiorDescription: string
        chooseInterior: string
    }
    promo: {
        bannerAria: string
        carouselRoleDescription: string
        previousPhoto: string
        nextPhoto: string
        choosePhoto: string
        showPhoto: string
        resumeAutoplay: string
        pauseAutoplay: string
    }
    footer: {
        aria: string
        homeLinkAria: string
        logoAlt: string
        description: string
        buyers: string
        delivery: string
        payment: string
        guarantees: string
        certificates: string
        consultation: string
        contacts: string
        address: string
        openingHours: string[]
        information: string
        aboutStore: string
        privacyPolicy: string
        termsOfUse: string
        copyright: string
        allRightsReserved: string
    }
}

export const translations: Record<Locale, TranslationMessages> = {
    en: {
        header: {
            homeLinkAria: 'SmEl — home',
            logoAlt: 'Smart Electric logo',
            searchProducts: 'Search products',
            find: 'Search',
            account: 'Account',
            favorites: 'Favorites',
            cart: 'Cart',
            language: 'Language',
            changeLanguage: 'Change language',
            openMenu: 'Open menu',
            closeMenu: 'Close menu',
            menu: 'Menu',
            primaryNavigation: 'Primary navigation',
        },
        navigation: {
            shopSections: 'Shop sections',
            home: 'Home',
            catalog: 'Catalog',
            offers: 'Promotions',
            discounts: 'Discounts',
            payment: 'Payment',
            delivery: 'Delivery',
            aboutCompany: 'About us',
        },
        home: {
            customerLinksAria: 'Customer information',
            guarantees: 'Warranty',
            certificates: 'Certificates',
            consultations: 'Consultations',
            aboutStore: 'About the store',
            interiorTitle: 'Interior design tool',
            interiorDescription: 'Choose a combination of wallpaper, socket, switch, and frame colors for your interior.',
            chooseInterior: 'Explore interiors',
        },
        promo: {
            bannerAria: 'Smart Electric photos',
            carouselRoleDescription: 'carousel',
            previousPhoto: 'Previous photo',
            nextPhoto: 'Next photo',
            choosePhoto: 'Choose a photo',
            showPhoto: 'Show photo {number}',
            resumeAutoplay: 'Resume slideshow',
            pauseAutoplay: 'Pause slideshow',
        },
        footer: {
            aria: 'Store footer',
            homeLinkAria: 'Smart Electric — home',
            logoAlt: 'Smart Electric logo',
            description: 'Smart Electric online electrical supplies store.',
            buyers: 'For customers',
            delivery: 'Delivery',
            payment: 'Payment',
            guarantees: 'Warranty',
            certificates: 'Certificates',
            consultation: 'Consultation',
            contacts: 'Contacts',
            address: 'Dnipro, 73 Lesia Ukrainka Avenue',
            openingHours: [
                'Mon–Fri — 10:00–16:00',
                'Sat–Sun — closed',
            ],
            information: 'Information',
            aboutStore: 'About the store',
            privacyPolicy: 'Privacy policy',
            termsOfUse: 'Terms of use',
            copyright: '© Smart Electric, {year}',
            allRightsReserved: 'All rights reserved',
        },
    },
    uk: {
        header: {
            homeLinkAria: 'SmEl — на головну',
            logoAlt: 'Логотип Smart Electric',
            searchProducts: 'Пошук товарів',
            find: 'Знайти',
            account: 'Обліковий запис',
            favorites: 'Обране',
            cart: 'Кошик',
            language: 'Мова',
            changeLanguage: 'Змінити мову',
            openMenu: 'Відкрити меню',
            closeMenu: 'Закрити меню',
            menu: 'Меню',
            primaryNavigation: 'Основна навігація',
        },
        navigation: {
            shopSections: 'Розділи магазину',
            home: 'Головна',
            catalog: 'Каталог',
            offers: 'Акції',
            discounts: 'Знижки',
            payment: 'Оплата',
            delivery: 'Доставка',
            aboutCompany: 'Про компанію',
        },
        home: {
            customerLinksAria: 'Інформація для покупців',
            guarantees: 'Гарантії',
            certificates: 'Сертифікати',
            consultations: 'Консультації',
            aboutStore: 'Про магазин',
            interiorTitle: 'Підбір інтер’єру',
            interiorDescription: 'Підберіть поєднання кольорів шпалер, розетки, вимикача та рамки для вашого інтер’єру.',
            chooseInterior: 'Підібрати інтер’єр',
        },
        promo: {
            bannerAria: 'Фотографії Smart Electric',
            carouselRoleDescription: 'карусель',
            previousPhoto: 'Попереднє фото',
            nextPhoto: 'Наступне фото',
            choosePhoto: 'Вибір фото',
            showPhoto: 'Показати фото {number}',
            resumeAutoplay: 'Продовжити зміну слайдів',
            pauseAutoplay: 'Зупинити зміну слайдів',
        },
        footer: {
            aria: 'Підвал магазину',
            homeLinkAria: 'Smart Electric — на головну',
            logoAlt: 'Логотип Smart Electric',
            description: 'Інтернет-магазин електротехнічної продукції Smart Electric.',
            buyers: 'Покупцям',
            delivery: 'Доставка',
            payment: 'Оплата',
            guarantees: 'Гарантії',
            certificates: 'Сертифікати',
            consultation: 'Консультація',
            contacts: 'Контакти',
            address: 'м. Дніпро, просп. Лесі Українки, 73',
            openingHours: [
                'Пн–Пт — з 10:00 до 16:00',
                'Сб–Нд — вихідний',
            ],
            information: 'Інформація',
            aboutStore: 'Про магазин',
            privacyPolicy: 'Політика конфіденційності',
            termsOfUse: 'Умови використання',
            copyright: '© Smart Electric, {year}',
            allRightsReserved: 'Усі права захищені',
        },
    },
    ru: {
        header: {
            homeLinkAria: 'SmEl — на главную',
            logoAlt: 'Логотип Smart Electric',
            searchProducts: 'Поиск товаров',
            find: 'Найти',
            account: 'Аккаунт',
            favorites: 'Избранное',
            cart: 'Корзина',
            language: 'Язык',
            changeLanguage: 'Переключить язык',
            openMenu: 'Открыть меню',
            closeMenu: 'Закрыть меню',
            menu: 'Меню',
            primaryNavigation: 'Основная навигация',
        },
        navigation: {
            shopSections: 'Разделы магазина',
            home: 'Главная',
            catalog: 'Каталог',
            offers: 'Акции',
            discounts: 'Скидки',
            payment: 'Оплата',
            delivery: 'Доставка',
            aboutCompany: 'О компании',
        },
        home: {
            customerLinksAria: 'Разделы для покупателей',
            guarantees: 'Гарантии',
            certificates: 'Сертификаты',
            consultations: 'Консультации',
            aboutStore: 'О магазине',
            interiorTitle: 'Подбор интерьера',
            interiorDescription: 'Подберите сочетание цветов обоев, розетки, выключателя и рамки для вашего интерьера.',
            chooseInterior: 'Подобрать интерьер',
        },
        promo: {
            bannerAria: 'Фотографии Smart Electric',
            carouselRoleDescription: 'карусель',
            previousPhoto: 'Предыдущее фото',
            nextPhoto: 'Следующее фото',
            choosePhoto: 'Выбор фото',
            showPhoto: 'Показать фото {number}',
            resumeAutoplay: 'Продолжить смену слайдов',
            pauseAutoplay: 'Остановить смену слайдов',
        },
        footer: {
            aria: 'Подвал магазина',
            homeLinkAria: 'Smart Electric — на главную',
            logoAlt: 'Логотип Smart Electric',
            description: 'Интернет-магазин электротехнической продукции Smart Electric.',
            buyers: 'Покупателям',
            delivery: 'Доставка',
            payment: 'Оплата',
            guarantees: 'Гарантии',
            certificates: 'Сертификаты',
            consultation: 'Консультация',
            contacts: 'Контакты',
            address: 'г. Днепр, пр. Леси Украинки, 73',
            openingHours: [
                'Пн-Пт — с 10:00 до 16:00',
                'Сб-Вс — выходной',
            ],
            information: 'Информация',
            aboutStore: 'О магазине',
            privacyPolicy: 'Политика конфиденциальности',
            termsOfUse: 'Условия использования',
            copyright: '© Smart Electric, {year}',
            allRightsReserved: 'Все права защищены',
        },
    },
}
