from selenium.webdriver.common.by import By

class MainLoc:
    FROM = By.XPATH, '//input[@id = "from"]'
    TO = By.XPATH, '//input[@id = "to"]'
    MAP_FROM = By.XPATH, '//*[contains(@class, "WayPointSmallLetter0")]/..//ymaps[@id]/ymaps'
    MAP_TO = By.XPATH, '//*[contains(@class, "WayPointSmallLetter1")]/..//ymaps[@id]/ymaps'

class PickerLoc:
    SHOWN = By.XPATH, '//*[@class="type-picker shown"]'
    TEXT = By.XPATH, '//*[@class="type-picker shown"]//div[@class="text"]'
    DURATION = By.XPATH, '//*[@class="type-picker shown"]//div[@class="duration"]'
    QUICK = By.XPATH, '//*[@class="type-picker shown"]//div[text()="Быстрый"]'
    OPT = By.XPATH, '//*[@class="type-picker shown"]//div[text()="Оптимальный"]'
    OWN = By.XPATH, '//*[@class="type-picker shown"]//div[text()="Свой"]'
    CAR = By.XPATH, '//*[@class="types-container"]/div/img[contains(@src, "car")]'
    WALK = By.XPATH, '//*[@class="types-container"]/div/img[contains(@src, "walk")]'
    TAXI = By.XPATH, '//*[@class="types-container"]/div/img[contains(@src, "taxi")]'
    BIKE = By.XPATH, '//*[@class="types-container"]/div/img[contains(@src, "bike")]'
    SCOOTER = By.XPATH, '//*[@class="types-container"]/div/img[contains(@src, "scooter")]'
    DRIVE = By.XPATH, '//*[@class="types-container"]/div/img[contains(@src, "drive")]'
    BOOK = By.XPATH, '//button[text() = "Забронировать"]'
    CALL_TAXI = By.XPATH, '//button[text() = "Вызвать такси"]'
    OWN_ACTIVE =  By.XPATH, '//*[@class="type-picker shown"]//div[contains(@class, "active") and text() = "Свой"]'

class TaxiLoc:
    WORK = By.XPATH, '//div[@class="tcard-title" and text() = "Рабочий"]'
    SLEEP = By.XPATH, '//div[@class="tcard-title" and text() = "Сонный"]'
    VACATION = By.XPATH, '//div[@class="tcard-title" and text() = "Отпускной"]'
    TALK = By.XPATH, '//div[@class="tcard-title" and text() = "Разговорчивый"]'
    CONS = By.XPATH, '//div[@class="tcard-title" and text() = "Утешительный"]'
    GLOSSY = By.XPATH, '//div[@class="tcard-title" and text() = "Глянцевый"]'
    ACTIVE = By.XPATH, '//div[@class="tariff-cards"]/div[@class="tcard active"]'
    INFO = By.XPATH, '//div[@class="tcard active"]//button[@customclass="tcard-i"]'
    INFO_ACTIVE = By.XPATH, '//div[@class="tcard active"]//div[@class="i-dPrefix"]'
    PHONE = By.XPATH, '//div[@class="np-text" and text() = "Телефон"]'
    PHONE_INPUT = By.XPATH, '//input[@id="phone"]'
    PHONE_NEXT = By.XPATH, '//button[@class="button full" and text() = "Далее"]'
    PHONE_CODE = By.XPATH, '//input[@id="code"]'
    PHONE_CONFIRM = By.XPATH, '//button[text() = "Подтвердить"]'
    PAYMETHOD = By.XPATH, '//div[@class="pp-text" and text() = "Способ оплаты"]'
    COMMENT = By.XPATH, '//label[@for="comment" and text() = "Комментарий водителю..."]'
    ORDER_REQ = By.XPATH, '//div[@class="reqs-head" and text() = "Требования к заказу"]'
    LAPTABLE = By.XPATH, '//*[contains(@class, "r-sw-label") and text() = "Столик для ноутбука"]/..//span'
    ORDER = By.XPATH, '//span[contains(text(), "Заказать")]'
    PRICE_ACTIVE = By.XPATH, '//div[@class="tcard active"]/div[@class="tcard-price"]'

class TaxiWaitLoc:
    TITLE = By.XPATH, '//*[contains(@class, "order-header-title") and text() = "Поиск машины"]'
    TIME = By.XPATH, '//*[contains(@class, "order-header-time")]'
    DETAILS = By.XPATH, '//div[text()="Детали"]/preceding-sibling::button'

class TaxiOrderLoc:
    TITLE = By.XPATH, '//*[contains(@class, "order-header-title") and contains(., "мин. и приедет")]'
    NUMBER = By.XPATH, '//div[@class="order-body"]//div[@class="number"]'
    ICON = By.XPATH, '//div[@class="order-body"]//div[@class="number"]/following-sibling::img'
    RATE = By.XPATH, '//*[contains(@class, "order-button")]/div[contains(@class, "order-btn-rating")]'
    PHOTO = By.XPATH, '//*[contains(@class, "order-button")]/div[contains(@class, "order-btn-rating")]/following-sibling::img'
    CANCEL = By.XPATH, '//div[text()="Отменить"]/preceding-sibling::button'

class OrderDetailsLoc:
    PHOTO = By.XPATH, '//*[contains(@class, "o-d-h") and text() = "Еще про поездку"]'
    PRICE = By.XPATH, '//div[text() = "Еще про поездку" and contains(@class, "o-d-h")]/following-sibling::div'
