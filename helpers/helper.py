import random

from constants import CallTaxiText
from locators import PickerLoc, TaxiLoc

def get_disable_type_name(key):
    my_dict = {PickerLoc.CAR : "Машина", PickerLoc.WALK : "Пешком", PickerLoc.TAXI : "Такси", PickerLoc.BIKE : "Велосипед", PickerLoc.SCOOTER : "Самокат", PickerLoc.DRIVE : "Драйв"}
    return my_dict[key]

def get_absent_type_name(key):
    my_dict = {TaxiLoc.WORK : "Рабочий", TaxiLoc.SLEEP : "Сонный", TaxiLoc.VACATION : "Отпускной", TaxiLoc.TALK : "Разговорчивый", TaxiLoc.CONS : "Утешительный", TaxiLoc.GLOSSY : "Глянцевый"}
    return my_dict[key]

def taxi_types_list():
    return [(TaxiLoc.WORK, CallTaxiText.WORK), (TaxiLoc.SLEEP, CallTaxiText.SLEEP), (TaxiLoc.VACATION, CallTaxiText.VACATION), (TaxiLoc.TALK, CallTaxiText.TALK), (TaxiLoc.CONS, CallTaxiText.CONS), (TaxiLoc.GLOSSY, CallTaxiText.GLOSSY)]

def get_absent_field_name(key):
    my_dict = {TaxiLoc.PHONE : "Телефон", TaxiLoc.PAYMETHOD : "Способ оплаты", TaxiLoc.COMMENT : "Комментарий", TaxiLoc.ORDER_REQ : "Требования к заказу"}
    return my_dict[key]

def create_phone_number():
    n = '8'
    for i in range(10):
        n += str(random.randint(0, 9))
    return n

    
