class Mobile:
    brand="iphone"
    
    #instance method
    def model(self):
        print("Model is 14 pro max")
        
    #class method
    @classmethod
    def brand_name(cls):
        print("Brand is:",cls.brand)
        
    #static method
    @staticmethod
    def price():
        print("Price is 1,00,000")
m=Mobile()#creating object

m.model()#calling instance method
m.brand_name()#calling class method
m.price()#calling static method
