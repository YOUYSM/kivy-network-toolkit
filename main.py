
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

from kivy.graphics import Color, RoundedRectangle

import socket
import uuid
import platform
import subprocess
import requests


# Rounded Button Class
class RoundButton(Button):

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        self.background_color = (0,0,0,0)

        with self.canvas.before:

            Color(0.2, 0.2, 0.2, 2)

            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[50]
            )

        self.bind(
            pos=self.update_rect,
            size=self.update_rect
        )

    def update_rect(self, *args):

        self.rect.pos = self.pos
        self.rect.size = self.size


class NetworkToolkit(App):

    def build(self):

        self.layout = BoxLayout(
            orientation='vertical',
            spacing=20,
            padding=20
        )

        # Title Label
        self.label = Label(
            text='Network Toolkit',
            font_size=30,
            size_hint=(1, 0.3)
        )

        # Rounded Buttons
        btn1 = RoundButton(
            text='Device Info',
            size_hint=(1, 0.15),
            font_size=45
        )

        btn2 = RoundButton(
            text='Public IP',
            size_hint=(1, 0.15),
            font_size=45
        )

        btn3 = RoundButton(
            text='MAC Address',
            size_hint=(1, 0.15),
            font_size=45
        )

        btn4 = RoundButton(
            text='Ping Test',
            size_hint=(1, 0.15),
            font_size=45
        )

        btn5 = RoundButton(
            text='Port Scan',
            size_hint=(1, 0.15),
            font_size=45
        )

        btn6 = RoundButton(
            text='WiFi Signal',
            size_hint=(1, 0.15),
            font_size=45
        )

        btn1.bind(on_press=self.device_info)
        btn2.bind(on_press=self.public_ip)
        btn3.bind(on_press=self.mac_address)
        btn4.bind(on_press=self.ping_test)
        btn5.bind(on_press=self.port_scan)
        btn6.bind(on_press=self.signal_strength)

        self.layout.add_widget(self.label)

        self.layout.add_widget(btn1)
        self.layout.add_widget(btn2)
        self.layout.add_widget(btn3)
        self.layout.add_widget(btn4)
        self.layout.add_widget(btn5)
        self.layout.add_widget(btn6)

        return self.layout

    def device_info(self, instance):

        hostname = socket.gethostname()

        local_ip = socket.gethostbyname(hostname)

        system = platform.system()

        platform_info = platform.platform()

        processor = platform.processor()

        self.label.text = (
            f'Hostname: {hostname}\n\n'
            f'Local IP: {local_ip}\n\n'
            f'System: {system}\n\n'
            f'Platform: {platform_info}\n\n'
            f'Processor: {processor}'
        )

    def public_ip(self, instance):

        try:

            ip = requests.get(
                'https://api.ipify.org'
            ).text

            self.label.text = (
                f'Public IP:\n\n{ip}'
            )

        except Exception as e:

            self.label.text = str(e)

    def mac_address(self, instance):

        mac = ':'.join([
            '{:02x}'.format(
                (uuid.getnode() >> elements) & 0xff
            )

            for elements in range(0, 48, 8)

        ][::-1])

        self.label.text = (
            f'MAC Address:\n\n{mac}'
        )

    def ping_test(self, instance):

        try:

            result = subprocess.getoutput(
                'ping -c 1 google.com'
            )

            self.label.text = result

        except Exception as e:

            self.label.text = str(e)

    def port_scan(self, instance):

        target = 'google.com'

        port = 80

        sock = socket.socket()

        result = sock.connect_ex(
            (target, port)
        )

        if result == 0:

            self.label.text = (
                f'{target}\n\n'
                f'Port {port} OPEN'
            )

        else:

            self.label.text = (
                f'{target}\n\n'
                f'Port {port} CLOSED'
            )

        sock.close()

    def signal_strength(self, instance):

        self.label.text = (
            'WiFi signal feature\n\n'
            'needs Android APIs'
        )


NetworkToolkit().run()
