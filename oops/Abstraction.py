from abc import ABC, abstractmethod

class PayementGateway(ABC) :

    @abstractmethod
    def doPayment(self):
        pass


class UPIPayementGateway(PayementGateway):
    def doPayment(self):
        print("I am UPI Payement Gateway")
    


# pg = PayementGateway()
# pg.doPayment()

ug = UPIPayementGateway()
ug.doPayment()