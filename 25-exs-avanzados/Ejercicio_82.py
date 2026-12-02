## Ejercicio 82

import random
import numpy as np

class CuentaBancaria:
  def __init__(self, num, nombre, email, saldo = 0):
    self.nombre = nombre
    self.num = num
    self.email = email
    self.saldo = saldo
    self.historial_transacciones = []  # Para las transacciones anteriores
      
  def deposito(self, monto):
    if monto <= 0:
      return "Error en el depósito."
    self.saldo += monto
    self.historial_transacciones.append(f"Depósito del monto: {monto:.1f}€")
    self.mensaje = f"El cliente '{self.nombre}' ha depositado un monto de {monto:.1f}€ en la cuenta n°{self.num}"  
    print(self.mensaje)
      
  def retiro(self, monto):
    if monto <= 0 or monto > self.saldo:
      return "Error en el retiro."
    self.saldo -= monto
    self.historial_transacciones.append(f"Retiro del monto: {monto:.1f}€")
    self.mensaje = f"El cliente '{self.nombre}' ha retirado un monto de {monto:.1f}€ de la cuenta n°{self.num}"
    print(self.mensaje)

  def transferir(self, cuenta_destino, monto):
    if monto <= 0 or monto > self.saldo:
      return "Error en la transferencia."
    self.saldo -= monto
    cuenta_destino.deposito(monto)
    self.historial_transacciones.append(f"Transferencia del monto: {monto:.1f}€ a la cuenta n°{cuenta_destino.num}")
    cuenta_destino.historial_transacciones.append(f"Recepción de un monto de: +{monto:.1f}€ de '{self.nombre}'")
    self.mensaje = f"Transferencia de {monto:.1f}€ de la cuenta n°{self.num} a la cuenta n°{cuenta_destino.num}"
    print(self.mensaje)

class Banco:
  def __init__(self):
    self.cuentas_bancarias = {}

  def crear_cuenta(self, num, nombre, email):
    if num in self.cuentas_bancarias:
      return f"El cliente {nombre} ya tiene una cuenta bancaria en nuestro banco."
    else: 
        nuevo_num = random.randint(1000, 5000)
        if nuevo_num not in self.cuentas_bancarias:
            self.cuentas_bancarias[nuevo_num] = CuentaBancaria(nuevo_num, nombre, email)
        print(f"La cuenta bancaria n°{nuevo_num}, cuyo titular es {nombre}, ha sido creada exitosamente.")
    return CuentaBancaria(nuevo_num, nombre, email)


## Pruebas / Llamadas
banco = Banco()
cuenta1 = banco.crear_cuenta(4557, "Julien", "Julien@gmail.com")
cuenta2 = banco.crear_cuenta(1176, "Daniel", "Daniel@gmail.com")
cuenta3 = banco.crear_cuenta(1176, "Daniel", "Daniel@gmail.com")
print("-" * 20)
if cuenta1 and cuenta2:
  print("Cuentas bancarias creadas:")
  print(f"Cuenta 1: Titular: {cuenta1.nombre} | N°: {cuenta1.num}")
  print(f"Cuenta 2: Titular: {cuenta2.nombre} | N°: {cuenta2.num}")

  cuenta1.deposito(100)
  cuenta1.transferir(cuenta2, 50)
  cuenta2.retiro(25)
  print("-" * 20)
  print("Saldo de las cuentas")
  print(f"Cuenta 1: {cuenta1.saldo:.1f}€")
  print(f"Cuenta 2: {cuenta2.saldo:.1f}€")
  # historial de transacciones de cuenta1
  print("-" * 20)
  print("Historial de transacciones de la cuenta1:")
  for h in cuenta1.historial_transacciones:
      print(h)
  print("-" * 20)
  print("Historial de transacciones de la cuenta2:")
  for h in cuenta2.historial_transacciones:
      print(h)