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
    payment: {
        breadcrumbsLabel: string
        home: string
        information: string
        title: string
        intro: string
        currencyNotice: string
        optionsLabel: string
        cashTitle: string
        cashDescription: string
        officeAddress: string
        cashlessTitle: string
        legalTitle: string
        legalDescription: string
        individualTitle: string
        individualDescription: string
        validityTitle: string
        validityDescription: string
        warningTitle: string
        warningDescription: string
    }
    discounts: {
        scheduleTitle: string
        amountHeader: string
        discountHeader: string
        andAbove: string
        noSchedule: string
        loading: string
        apiError: string
        retry: string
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
        payment: {
            breadcrumbsLabel: 'Breadcrumb', home: 'Home', information: 'Information',
            title: 'Payment information',
            intro: 'Cash and non-cash payments are accepted. Payment is made in the national currency of Ukraine — the hryvnia.',
            currencyNotice: 'Payment is made in hryvnias (UAH)',
            optionsLabel: 'Payment options',
            cashTitle: 'Cash payment',
            cashDescription: 'Dear customers, you can pay for your order in cash <strong>only</strong> at our office.',
            officeAddress: 'Dnipro, 73 Lesi Ukrainky Avenue',
            cashlessTitle: 'Cashless payment',
            legalTitle: 'For legal entities',
            legalDescription: 'When a legal entity places an order, an invoice is issued and sent to the customer by available means of communication. After the invoice is paid, the goods are delivered together with the complete set of documents required for accounting.',
            individualTitle: 'For individuals',
            individualDescription: 'An order placed by an individual can be paid by bank transfer through any bank operating in Ukraine. The bank charges a fee according to its internal tariffs, usually about 1% of the transfer amount.',
            validityTitle: 'Invoice validity period',
            validityDescription: 'The invoice is valid for one banking day from the date of issue.',
            warningTitle: 'Important',
            warningDescription: 'If you need to pay an expired invoice, please contact us to confirm the price and product availability in stock.',
        },
        discounts: {
            scheduleTitle: 'Discount schedule',
            amountHeader: 'Order amount, UAH',
            discountHeader: 'Discount, %',
            andAbove: 'and above',
            noSchedule: 'There are currently no discounts',
            loading: 'Loading the discount schedule…',
            apiError: 'The discount schedule could not be loaded.',
            retry: 'Try again',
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
        payment: {
            breadcrumbsLabel: 'Навігаційна стежка', home: 'На головну', information: 'Інформація',
            title: 'Інформація про оплату',
            intro: 'До оплати приймаються готівкові та безготівкові грошові кошти. Оплата здійснюється в національній валюті України — гривні.',
            currencyNotice: 'Оплата проводиться в гривні (UAH)',
            optionsLabel: 'Варіанти оплати',
            cashTitle: 'Оплата готівкою',
            cashDescription: 'Шановні клієнти, оплатити замовлення готівковими грошима Ви можете <strong>тільки</strong> в нашому офісі.',
            officeAddress: 'м. Дніпро, просп. Лесі Українки, 73',
            cashlessTitle: 'Безготівковий розрахунок',
            legalTitle: 'Для юридичних осіб',
            legalDescription: 'Під час оформлення замовлення клієнтами-юридичними особами формується рахунок на оплату, який передається клієнту засобами зв’язку. Після оплати рахунку здійснюється доставка товару та пакета всіх необхідних для бухгалтерії документів.',
            individualTitle: 'Для фізичних осіб',
            individualDescription: 'Замовлення, сформоване на фізичну особу, можна оплатити безготівковим банківським переказом через будь-який банк, що діє на території України. При цьому банк утримає комісію відповідно до своїх внутрішніх тарифів, зазвичай це близько 1% від суми переказу.',
            validityTitle: 'Термін дії рахунку-фактури',
            validityDescription: 'Складає 1 банківський день від дати виписки.',
            warningTitle: 'Важливо',
            warningDescription: 'У разі оплати простроченого рахунку необхідно зв’язатися з нами для уточнення ціни та наявності товару на складі.',
        },
        discounts: {
            scheduleTitle: 'Шкала знижок',
            amountHeader: 'Сума замовлення, грн',
            discountHeader: 'Знижка, %',
            andAbove: 'і більше',
            noSchedule: 'Наразі знижки відсутні',
            loading: 'Завантаження шкали знижок…',
            apiError: 'Не вдалося завантажити шкалу знижок.',
            retry: 'Спробувати ще раз',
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
        payment: {
            breadcrumbsLabel: 'Навигационная цепочка', home: 'На главную', information: 'Информация',
            title: 'Информация об оплате',
            intro: 'К оплате принимаются наличные и безналичные денежные средства. Оплата производится в национальной валюте Украины — гривне.',
            currencyNotice: 'Оплата производится в гривне (UAH)',
            optionsLabel: 'Варианты оплаты',
            cashTitle: 'Оплата наличными',
            cashDescription: 'Уважаемые клиенты, оплатить заказ наличными деньгами Вы можете <strong>только</strong> в нашем офисе.',
            officeAddress: 'г. Днепр, просп. Леси Украинки, 73',
            cashlessTitle: 'Безналичный расчёт',
            legalTitle: 'Для юридических лиц',
            legalDescription: 'При оформлении заказа клиентами-юридическими лицами формируется счёт на оплату, который передаётся клиенту средствами связи. После оплаты счёта производится доставка товара и пакета всех необходимых для бухгалтерии документов.',
            individualTitle: 'Для физических лиц',
            individualDescription: 'Заказ, сформированный на физическое лицо, можно оплатить безналичным банковским переводом через любой банк, действующий на территории Украины. При этом банком будет удержана комиссия в соответствии со своими внутренними тарифами, обычно это около 1% от суммы перевода.',
            validityTitle: 'Срок действия счёта-фактуры',
            validityDescription: 'Составляет 1 банковский день от даты выписки.',
            warningTitle: 'Важно',
            warningDescription: 'В случае оплаты просроченного счёта необходимо связаться с нами для уточнения цены и наличия товара на складе.',
        },
        discounts: {
            scheduleTitle: 'Шкала скидок',
            amountHeader: 'Сумма заказа, грн',
            discountHeader: 'Скидка, %',
            andAbove: 'и выше',
            noSchedule: 'На данный момент скидок нет',
            loading: 'Загрузка шкалы скидок…',
            apiError: 'Не удалось загрузить шкалу скидок.',
            retry: 'Попробовать ещё раз',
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
