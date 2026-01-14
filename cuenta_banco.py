class CuentaBanco:
    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        """
        Constructor de la clase CuentaBanco.

        :param titular: Nombre del titular de la cuenta
        :param saldo_inicial: Saldo inicial de la cuenta
        """
        if not isinstance(titular, str):
            raise TypeError("El titular debe ser una cadena de texto.")

        if not isinstance(saldo_inicial, (int, float)):
            raise TypeError("El saldo inicial debe ser numérico.")

        if saldo_inicial < 0:
            raise ValueError("El saldo inicial no puede ser negativo.")

        self.titular = titular
        self.__saldo = float(saldo_inicial)

    def deposito_cuenta(self, monto: float):
        """
        Deposita un monto en la cuenta.
        """
        if not isinstance(monto, (int, float)):
            raise TypeError("El monto debe ser numérico.")

        if monto <= 0:
            raise ValueError("El monto a depositar debe ser mayor que cero.")

        self.__saldo += monto

    def retiro_cuenta(self, monto: float):
        """
        Retira un monto de la cuenta.
        """
        if not isinstance(monto, (int, float)):
            raise TypeError("El monto debe ser numérico.")

        if monto <= 0:
            raise ValueError("El monto a retirar debe ser mayor que cero.")

        if monto > self.__saldo:
            raise ValueError("Saldo insuficiente para realizar el retiro.")

        self.__saldo -= monto

    def transferencia_cuenta(self, monto: float, cuenta_destino):
        """
        Transfiere un monto a otra cuenta bancaria.
        """
        if not isinstance(cuenta_destino, CuentaBanco):
            raise TypeError("La cuenta destino debe ser una instancia de CuentaBanco.")

        self.retiro_cuenta(monto)
        cuenta_destino.deposito_cuenta(monto)

    def saldo_cuenta(self) -> float:
        """
        Retorna el saldo actual de la cuenta.
        """
        return self.__saldo
