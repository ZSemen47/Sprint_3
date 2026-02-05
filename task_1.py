import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items
    
    @property
    def number_items(self):
        return self.__number_items
    
    @property
    def item_price(self):
        return self.__item_price
    
    @property
    def tax_rate(self):
        return self.__tax_rate
    
    @number_items.setter
    def number_items(self, value):
        self.__number_items = value

    def add_item_to_cheque(self, name):
        if len(name) > 40 or len(name) == 0:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.name_items.append(name)
            self.number_items += 1
    
    def delete_item_from_check(self,name):
        if name not in self.name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.name_items.remove(name)
            self.number_items -= 1

    def check_amount(self):
        total = []
        for item in self.name_items:
            total.append(self.item_price[item])
        if len(self.name_items) > 10:
            total_sum = sum(total) * 0.9
        else:
            total_sum = sum(total)
        print(f'Общая сумма покупок {total_sum}')

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for item in self.name_items:
            if self.tax_rate[item] == 20:
                twenty_percent_tax.append(item)
                total.append(self.item_price[item])
            else:
                pass
        print(twenty_percent_tax, total)    
        if len(self.name_items) > 10:
            total_sum_with_discount = sum(total) * 0.9
            total_sum_nds = total_sum_with_discount * 0.2
        else:
            total_sum_nds = sum(total) * 0.2
        print(total_sum_nds)    
        
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        for item in self.name_items:
            if self.tax_rate[item] == 10:
                ten_percent_tax.append(item)
                total.append(self.item_price[item])
            else:
                pass
        print(ten_percent_tax, total)    
        if len(self.name_items) > 10:
            total_sum_with_discount = sum(total) * 0.9
            total_sum_nds = total_sum_with_discount * 0.1
        else:
            total_sum_nds = sum(total) * 0.1
        print(total_sum_nds)  

    def total_tax(self):
        total_nds_sum = 0
        for item in self.name_items:
            total_nds_sum += self.tax_rate[item]
        print(total_nds_sum)    
        
    @staticmethod
    def get_telephone_number(telephone_number):
        if len(str(telephone_number)) < 10:
            raise ValueError('Необходимо ввести цифры')
        elif len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        else:
            print(f'+7{telephone_number}')


purchase1 = OnlineSalesRegisterCollector()
purchase1.add_item_to_cheque('чипсы')
purchase1.add_item_to_cheque('кола')
purchase1.add_item_to_cheque('молоко')
purchase1.add_item_to_cheque('кефир')
purchase1.check_amount()
purchase1.twenty_percent_tax_calculation()
purchase1.ten_percent_tax_calculation()
purchase1.total_tax()
purchase1.get_telephone_number(80055535355)