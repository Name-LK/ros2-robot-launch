import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import serial
import time
import math

# Ajuste esta porta para a porta serial do seu Arduino
# No Linux, geralmente é /dev/ttyUSB0 ou /dev/ttyACM0
ARDUINO_PORT = '/dev/ttyACM0' 

# Parâmetros do seu robô (meça isso no seu veículo)
WHEEL_BASE = 0.25  # Distância entre as rodas em metros
WHEEL_RADIUS = 0.05  # Raio da roda em metros
MAX_RPM = 200 # RPM máximo do seu motor

class SerialBridgeNode(Node):
    def __init__(self):
        super().__init__('serial_bridge_node')
        self.get_logger().info(f"Iniciando o nó de ponte serial na porta {ARDUINO_PORT}")

        # Tenta conectar ao Arduino
        try:
            self.arduino = serial.Serial(ARDUINO_PORT, 9600, timeout=1)
            time.sleep(2) # Espera a conexão serial estabilizar
            self.get_logger().info("Conexão com o Arduino estabelecida.")
        except serial.SerialException as e:
            self.get_logger().error(f"Erro ao conectar com o Arduino: {e}")
            self.destroy_node()
            rclpy.shutdown()
            return

        # Cria o subscriber para o tópico /cmd_vel
        self.subscription = self.create_subscription(
            Twist,
            'cmd_vel',
            self.cmd_vel_callback,
            10)
        self.subscription  # Prevenir "unused variable" warning

    def cmd_vel_callback(self, msg):
        # Extrai as velocidades linear (para frente/trás) e angular (giro)
        linear_x = msg.linear.x
        angular_z = msg.angular.z

        # --- Cinemática Inversa do Robô Diferencial ---
        # Calcula a velocidade de cada roda (em m/s)
        # V_direita = linear_x + (angular_z * WHEEL_BASE / 2)
        # V_esquerda = linear_x - (angular_z * WHEEL_BASE / 2)

        # Converte velocidade da roda (m/s) para RPM (rotações por minuto)
        # rad_per_sec = V_roda / WHEEL_RADIUS
        # rpm = rad_per_sec * 60 / (2 * math.pi)

        # Para simplificar, podemos mapear diretamente para um valor de PWM (-255 a 255)
        # Este é um método mais simples e direto para começar.

        # Mapeia a velocidade angular para um valor de giro
        # Quando angular_z é positivo, o robô vira para a esquerda (roda direita mais rápida)
        turn_speed = angular_z * 150 # Fator de escala, ajuste conforme necessário

        # Mapeia a velocidade linear para um valor de velocidade base
        forward_speed = linear_x * 200 # Fator de escala, ajuste conforme necessário

        # Calcula a velocidade final de cada motor (em um valor de -255 a 255)
        speed_right = forward_speed + turn_speed
        speed_left = forward_speed - turn_speed

        # Limita os valores entre -255 e 255
        speed_right = max(min(speed_right, 255), -255)
        speed_left = max(min(speed_left, 255), -255)

        # Formata o comando para enviar ao Arduino. Ex: "M,150,-150\n"
        # M = Motor, seguido da velocidade da esquerda, e depois da direita
        command = f"M,{int(speed_left)},{int(speed_right)}\n"

        # Envia o comando pela serial
        self.arduino.write(command.encode('utf-8'))
        self.get_logger().debug(f'Enviando comando: "{command.strip()}"')

def main(args=None):
    rclpy.init(args=args)
    serial_bridge_node = SerialBridgeNode()
    if rclpy.ok():
        rclpy.spin(serial_bridge_node)
    serial_bridge_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()